## Deprecated

- `POST /Bill/approval/{idBill}`: This endpoint (Send a bill to approval, operationId `bill_SendToApprovalBill`) is now deprecated. The spec gives no sunset date.

## Needs review

- `POST /Bill/approval/{idBill}`: The spec doesn't name a replacement endpoint or say why the endpoint is deprecated, and its description is unchanged. Confirm what clients should use instead and whether there's a removal date before publishing. The other operation on this path, `PUT /Bill/approval/{idBill}` (Change bill approvers), isn't deprecated.
