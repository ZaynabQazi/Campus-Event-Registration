# Task 4 — Security and Input Review

| Risk reviewed | Mitigation in this prototype | Remaining limitation |
|---|---|---|
| Unvalidated user input | Validate positive integer event IDs/capacity, non-empty title/name, existing event, duplicate name, and capacity. CLI catches expected conversion and business-rule errors. | The CLI is a local prototype and does not implement identity verification. |
| Excessive / unauthenticated administrator access | No external network or privileged OS operations are performed. | “Add event (admin)” is only a menu label; anyone running the program can choose it. Production use requires authentication and authorization. |
| Exposed secrets | No credentials, API keys, or secrets are stored in source code. | If external services are added later, use environment secrets and never commit credentials. |
| Data integrity / persistence | Duplicate event IDs are rejected; registrations are checked before mutation. | In-memory data is lost at exit; persistent storage would require transactional and access-control design. |

## Corrections applied
- Centralized input/business validation in `Event` and `EventService`.
- Added explicit checks for invalid event IDs, duplicate registrations, empty names, and capacity boundaries.
- Avoided storing secrets or adding unnecessary network/database dependencies.
- Names are limited to 100 printable characters (blocks terminal escape sequences).
- Ctrl+C or closed input now exits cleanly; number errors show a clear message.
- CI token limited to `permissions: contents: read`.
