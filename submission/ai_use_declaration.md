# AI-Use Declaration

An AI assistant was used to draft the requirements register, code structure, tests, documentation, hardening fixes and CI configuration. The generated material was inspected and adapted to the supplied examination scenario. The implementation and tests were executed locally. The student remains responsible for understanding, checking, and explaining every submitted file.

**Manually verified item:** The capacity guard in `EventService.register_student()` uses `len(event.registrations) >= event.capacity`, and the capacity-boundary test verifies that an additional student is rejected when the event is full.
