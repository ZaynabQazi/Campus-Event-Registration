# Task 2 — AI-Assisted Code Review Note

**Accepted improvement:** Keep registration validation inside `EventService` rather than duplicating it in the CLI. This makes the rules reusable and directly testable.

**Rejected/modified suggestion:** A database-backed repository and authentication layer would be unnecessary for the stated in-memory command-line prototype. The scenario does not require persistence or login, so these features were not added.

**Design principle:** Separation of concerns. `models.py` defines the event data model, `service.py` contains business rules, and `cli.py` handles interaction.

## Code-specific review (`service.py`, `_clean_name`)
**Accepted:** apply `unicodedata.normalize("NFC", ...)`, because composed and decomposed forms of the same name passed the duplicate check.

**Rejected:** also removing accents from names. It would treat "Jose" and "José" as the same student and could block a valid registration.
