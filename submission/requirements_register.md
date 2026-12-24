# Task 1 — Requirements Register

| ID | Type | Requirement | Verification |
|---|---|---|---|
| FR-01 | Functional | The system shall allow an administrator to add an event with an ID, title, and capacity. | Add a valid event and confirm it appears in the event list. |
| FR-02 | Functional | Students shall be able to view all available events and their remaining/used capacity. | List events and inspect the displayed title and registration count. |
| FR-03 | Functional | Students shall be able to register for an existing event using their name and event ID. | Register a valid student and confirm the name is stored. |
| FR-04 | Functional | Students shall be able to cancel an existing registration. | Cancel a registered student and confirm their name is removed. |
| FR-05 | Functional | The system shall reject an empty or whitespace-only student name. | Submit empty and whitespace-only names; expect validation error. |
| FR-06 | Functional | The system shall reject duplicate registrations for the same event. | Register a name, then submit the same name with different letter case; expect rejection. |
| FR-07 | Functional | The system shall reject registration when an event is at capacity. | Fill an event to capacity and attempt one more registration. |
| FR-08 | Functional | The system shall reject an event ID that does not identify an existing event. | Register using an unknown ID; expect a not-found error. |
| NFR-01 | Non-functional | The application shall provide clear text feedback for successful actions and validation failures. | Manually exercise success and error paths and inspect CLI messages. |
| NFR-02 | Non-functional | Business rules shall be separated from command-line interaction to support maintainability and automated testing. | Inspect module boundaries and test the service without CLI input. |

## Two measurable requirements
| ID | Vague version | Measurable version |
|---|---|---|
| NFR-01 | "The system should give good feedback." | Every menu action prints a success or error message; no invalid input causes an uncaught exception. |
| NFR-02 | "The code should be maintainable." | All registration rules can be tested through `EventService` without calling `input()`. |

1. **NFR-01 (measurable):** Every supported CLI operation shall print a success message after completion; invalid input shall print an error message rather than terminate with an uncaught exception. **Test:** exercise each menu action with valid and invalid input and inspect output/exit behavior.
2. **NFR-02 (measurable):** Registration rules shall be testable by importing `EventService` without invoking `input()` or starting the CLI. **Test:** run the pytest suite directly against `EventService`.

## Ambiguity / clarification
The scenario says “available events” but does not define whether a full event should remain visible. **Clarification question:** Should full events remain listed with a “Full” status, or should the system hide them from students? **Prototype decision:** Keep all events visible and show the registration count; reject registration when full.

## MoSCoW backlog
| Priority | User story | Reason (Must-have only) |
|---|---|---|
| Must | As an administrator, I can add an event with a unique ID, title, and capacity. | Events must exist before students can register. |
| Must | As a student, I can view the event list and capacity. | Students need to choose an event. |
| Must | As a student, I can register for an existing event. | Registration is the core purpose. |
| Must | As a student, I can cancel my registration. | Cancellation is explicitly required by the scenario. |
| Must | As a student, I cannot register with an empty name, unknown event ID, duplicate entry, or full event. | Prevents invalid registrations as required. |
| Should | As a student, I receive clear feedback after each operation. | Improves usability and makes outcomes understandable. |
| Could | As a student, I can see a remaining-seat count. | Useful convenience, but not essential to the minimum prototype. |
| Won't (this version) | As a student, I can log in with a university account. | Authentication is not specified in the scenario and is outside this prototype. |

## AI prompt log
**Prompt used:** “From this university Campus Event Registration scenario, extract only requirements directly supported by the text. Separate functional and non-functional requirements, identify ambiguities, and do not invent authentication, payment, email, database, or deployment requirements. Provide testable wording and MoSCoW user stories.”

**Rejected/corrected AI-style suggestion:** Adding student login and email confirmation as mandatory requirements. These are not stated in the scenario, so they were excluded from the required scope and listed as out-of-scope instead.
