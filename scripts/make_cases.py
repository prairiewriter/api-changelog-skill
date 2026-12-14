"""Build eval cases for the api-changelog skill.

Each case is a pair of specs (before.yaml, after.yaml) with one controlled
change, plus an answer key. The base specs aren't edited by hand: this script
picks targets with fixed rules, so the same spec always gives the same cases.

Usage:
    python scripts/make_cases.py [SPEC ...]

With no arguments, it uses every .yaml file in specs/ plus the sample spec in
evals/fixtures/. Cases go to evals/work/<spec>-<case>/, answer keys to
evals/answers/<spec>-<case>.json. Both folders are rebuilt on every run.
"""

import copy
import json
import shutil
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / "evals" / "work"
ANSWERS = ROOT / "evals" / "answers"
METHODS = ["get", "post", "put", "patch", "delete"]


class Skip(Exception):
    """Raised when a spec has no suitable target for a case."""


def load(path):
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)


def dump(spec, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        yaml.safe_dump(spec, f, sort_keys=False, allow_unicode=True, width=1000)


def resolve(spec, node):
    """Follow a local $ref such as #/components/schemas/Payment."""
    seen = 0
    while isinstance(node, dict) and "$ref" in node and seen < 10:
        ref = node["$ref"]
        if not ref.startswith("#/"):
            raise Skip(f"external $ref not supported: {ref}")
        node = spec
        for part in ref[2:].split("/"):
            node = node[part.replace("~1", "/").replace("~0", "~")]
        seen += 1
    return node


def operations(spec):
    """Yield (path, method, operation) in a fixed order."""
    for path in sorted((spec.get("paths") or {}).keys()):
        item = spec["paths"][path] or {}
        for method in METHODS:
            if isinstance(item.get(method), dict):
                yield path, method, item[method]


def endpoint(path, method):
    return f"{method.upper()} {path}"


# Each case function edits `after` in place and returns the answer key.

def remove_endpoint(before, after):
    ops = list(operations(after))
    if len(ops) < 2:
        raise Skip("needs at least two operations")
    path, method, _ = ops[-1]
    del after["paths"][path][method]
    if not any(m in after["paths"][path] for m in METHODS):
        del after["paths"][path]
    return {
        "title": "Endpoint removed",
        "change": f"Removed {endpoint(path, method)}.",
        "expect": "breaking",
        "must_mention": [path],
    }


def add_endpoint(before, after):
    path = "/eval-added/status"
    if path in after.get("paths", {}):
        raise Skip("path already exists")
    after.setdefault("paths", {})[path] = {
        "get": {
            "operationId": "evalGetStatus",
            "summary": "Get service status",
            "responses": {"200": {"description": "The service status."}},
        }
    }
    return {
        "title": "Endpoint added",
        "change": f"Added GET {path}.",
        "expect": "new",
        "must_mention": [path],
    }


def make_param_required(before, after):
    for path, method, op in operations(after):
        for p in op.get("parameters") or []:
            if "$ref" in p:
                continue  # shared parameters would change other endpoints too
            if p.get("in") == "query" and not p.get("required", False):
                p["required"] = True
                return {
                    "title": "Optional query parameter made required",
                    "change": f"Made the {p['name']} query parameter required on {endpoint(path, method)}.",
                    "expect": "breaking",
                    "must_mention": [path, p["name"]],
                }
    raise Skip("no inline optional query parameter")


def add_optional_param(before, after):
    for path, method, op in operations(after):
        if method != "get":
            continue
        params = op.setdefault("parameters", [])
        names = {p.get("name") for p in params if isinstance(p, dict)}
        if "evalSortOrder" in names:
            continue
        params.append({
            "name": "evalSortOrder",
            "in": "query",
            "required": False,
            "description": "Sort order for the results.",
            "schema": {"type": "string", "enum": ["asc", "desc"]},
        })
        return {
            "title": "Optional query parameter added",
            "change": f"Added the optional evalSortOrder query parameter to {endpoint(path, method)}.",
            "expect": "new",
            "must_mention": [path, "evalSortOrder"],
        }
    raise Skip("no GET operation")


def deprecate_endpoint(before, after):
    for path, method, op in operations(after):
        if not op.get("deprecated"):
            op["deprecated"] = True
            return {
                "title": "Endpoint deprecated",
                "change": f"Marked {endpoint(path, method)} as deprecated.",
                "expect": "deprecated",
                "must_mention": [path],
            }
    raise Skip("every operation is already deprecated")


def docs_only(before, after):
    for path, method, op in operations(after):
        op["description"] = (op.get("description") or "") + " Updated wording for the eval."
        return {
            "title": "Documentation-only change",
            "change": f"Changed only the description of {endpoint(path, method)}.",
            "expect": "none",
            "must_mention": [],
        }
    raise Skip("no operations")


def remove_response_field(before, after):
    for path, method, op in operations(after):
        if method != "get":
            continue
        ok = (op.get("responses") or {}).get("200") or {}
        media = ((ok.get("content") or {}).get("application/json") or {})
        schema = media.get("schema")
        if not isinstance(schema, dict):
            continue
        if schema.get("type") == "array" and isinstance(schema.get("items"), dict):
            schema = schema["items"]
        if "$ref" not in schema or not schema["$ref"].startswith("#/components/schemas/"):
            continue
        name = schema["$ref"].rsplit("/", 1)[-1]
        target = resolve(after, schema)
        props = target.get("properties") or {}
        required = set(target.get("required") or [])
        optional = [k for k in props if k not in required]
        if len(props) < 2 or not optional:
            continue
        field = optional[-1]
        del props[field]
        return {
            "title": "Optional response field removed",
            "change": f"Removed the optional {field} property from the {name} schema "
                      f"(returned by {endpoint(path, method)} and any other endpoint using it).",
            # oasdiff rates this as info, not breaking, but clients that read the
            # field will break. A good entry flags it; either section can be right.
            "expect": "judgment",
            "must_mention": [field],
            "note": "oasdiff reports this as info. Pass if it's listed under Breaking changes "
                    "or Changed with a note that clients reading the field are affected.",
        }
    raise Skip("no GET 200 JSON response with a component schema and an optional property")


def several_changes(before, after):
    """One release with several changes, like a real one. Applies the other
    cases' changes together. Deprecation picks an endpoint that no other change
    touched, so each change has its own entry."""
    parts = []
    # The new endpoint comes last, so no other change lands on it.
    for fn in (remove_endpoint, make_param_required, add_optional_param, remove_response_field, add_endpoint):
        try:
            parts.append(fn(before, after))
        except Skip:
            continue
    touched = {p["must_mention"][0] for p in parts if p["must_mention"] and p["must_mention"][0].startswith("/")}
    for path, method, op in operations(after):
        if path not in touched and not op.get("deprecated"):
            op["deprecated"] = True
            parts.append({
                "title": "Endpoint deprecated",
                "change": f"Marked {endpoint(path, method)} as deprecated.",
                "expect": "deprecated",
                "must_mention": [path],
            })
            break
    if len(parts) < 3:
        raise Skip("fewer than three of the changes apply to this spec")
    return {
        "title": "Several changes at once",
        "change": " ".join(p["change"] for p in parts),
        "expect": "multi",
        "parts": parts,
        "must_mention": sorted({m for p in parts for m in p["must_mention"]}),
    }


CASES = [
    ("01-remove-endpoint", remove_endpoint),
    ("02-add-endpoint", add_endpoint),
    ("03-param-required", make_param_required),
    ("04-add-optional-param", add_optional_param),
    ("05-deprecate-endpoint", deprecate_endpoint),
    ("06-docs-only", docs_only),
    ("07-remove-response-field", remove_response_field),
    ("08-several-changes", several_changes),
]


def main(args):
    specs = [Path(a) for a in args] or sorted((ROOT / "specs").glob("*.yaml")) + [
        ROOT / "evals" / "fixtures" / "sample-payments.yaml"
    ]
    for folder in (WORK, ANSWERS):
        if folder.exists():
            shutil.rmtree(folder)
        folder.mkdir(parents=True)

    made = 0
    for spec_path in specs:
        base = load(spec_path)
        stem = spec_path.stem
        for case_id, fn in CASES:
            name = f"{stem}-{case_id}"
            before, after = copy.deepcopy(base), copy.deepcopy(base)
            try:
                answer = fn(before, after)
            except Skip as e:
                print(f"skip  {name}: {e}")
                continue
            dump(before, WORK / name / "before.yaml")
            dump(after, WORK / name / "after.yaml")
            answer.update({"case": name, "spec": stem})
            (ANSWERS / f"{name}.json").write_text(json.dumps(answer, indent=2) + "\n", encoding="utf-8")
            print(f"made  {name}: {answer['change']}")
            made += 1
    print(f"\n{made} cases in {WORK.relative_to(ROOT)}, answer keys in {ANSWERS.relative_to(ROOT)}")


if __name__ == "__main__":
    main(sys.argv[1:])
