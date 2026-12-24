# Task 3 — Defect Demonstration and Fix

The supplied defect is an off-by-one capacity error: allowing a registration when the current registration count is already equal to capacity.

**Defective condition (do not use):** `len(event.registrations) > event.capacity`

**Why it fails:** When current registrations equal capacity, `count > capacity` is false, so an extra student is incorrectly accepted.

**Correct condition in submitted code:** `len(event.registrations) >= event.capacity`

**Verification:** `test_capacity_limit_is_enforced` fills the event to its capacity and asserts that the next registration raises `ValueError`. Run `pytest -q` to verify the fixed implementation.

The defective variant is documented here rather than left in the final source tree, so the submitted application remains correct. Capture a local failing run using the defective condition if the examiner requires a screenshot of the actual failure/fix sequence.
