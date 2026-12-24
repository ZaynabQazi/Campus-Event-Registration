# Task 3 — Defect Demonstration and Fix

The supplied defect is an off-by-one capacity error: allowing a registration when the current registration count is already equal to capacity.

**Defective condition (do not use):** `len(event.registrations) > event.capacity`

**Why it fails:** When current registrations equal capacity, `count > capacity` is false, so an extra student is incorrectly accepted.

**Correct condition in submitted code:** `len(event.registrations) >= event.capacity`

**Verification:** `test_capacity_limit_is_enforced` fills the event to its capacity and asserts that the next registration raises `ValueError`. Run `pytest -q` to verify the fixed implementation.

The defective variant is documented here rather than left in the final source tree, so the submitted application remains correct. Capture a local failing run using the defective condition if the examiner requires a screenshot of the actual failure/fix sequence.

## Second defect (found by new boundary tests)
`register_student` only stripped outer spaces, so "Ali Khan" and "Ali  Khan" could both register.
`test_spacing_variants_are_duplicates` failed (DID NOT RAISE) before the fix and passes after `_clean_name` collapses whitespace.

## AI diagnosis and verification
**Test output:** `test_capacity_limit_is_enforced` failed with `DID NOT RAISE ValueError` (`task3_failing_output.txt`).

**Initial AI diagnosis (Claude):** the capacity check uses `>` instead of `>=`, so a registration is accepted when the count already equals capacity.

**Verification:** with capacity 2 and two students, `2 > 2` is false and a third student is added. Restoring `>=` made the same test pass (`task3_passing_output.txt`).

## Third defect (surviving the first test suite)
"José" typed as one character (U+00E9) or as "e" plus an accent (U+0301) registered twice. `test_unicode_variants_are_duplicates` failed before the NFC fix (`task3_unicode_failing.txt`) and passes after it (`local_test_report.txt`).

## What coverage does not prove
The first suite had 95% coverage and all tests passed, yet the Unicode duplicate defect existed. Coverage shows which lines and branches ran, not whether the behaviour is correct for every input.
