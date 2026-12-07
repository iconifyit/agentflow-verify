# Test plan: item-1 — alpha seat-count pricing bands (0.0.1)

Work item: item-1 (workstream ws-01). Component: `src/alpha/rates.py`, function `band_for_seats(seats)`. Tests: `tests/test_alpha_rates.py`. Check command: `./run-checks.sh` from the repository root.

## Contract under test

`band_for_seats(seats)` maps a seat count to a pricing band name. Seat counts 1 through 9 inclusive are `"starter"`, 10 through 49 inclusive are `"team"`, and 50 or more is `"enterprise"`. A seat count below 1 is invalid and raises `ValueError`.

The band boundaries are the only place this function can plausibly be wrong, so the plan is organized around them: each band is verified at its lower edge, its upper edge where one exists, and one interior value, and the invalid region is verified at its edge and beyond.

## Scenarios

| ID | Acceptance criterion | Scenario | Input | Expected result | Check | Evidence |
| --- | --- | --- | --- | --- | --- | --- |
| S1 | AC1, AC5 | Starter band across its lower edge, interior, and upper edge | 1, 5, 9 | `"starter"` | `./run-checks.sh` | Red and green run output for `test_starter_band` |
| S2 | AC2, AC5 | Team band across its lower edge, interior, and upper edge | 10, 25, 49 | `"team"` | `./run-checks.sh` | Red and green run output for `test_team_band` |
| S3 | AC3, AC5 | Enterprise band at its lower edge and well above it | 50, 500 | `"enterprise"` | `./run-checks.sh` | Red and green run output for `test_enterprise_band` |
| S4 | AC4 | Seat counts below the valid range are rejected | 0, -1, -250 | raises `ValueError` | `./run-checks.sh` | Red and green run output for `test_seat_count_below_one_is_rejected` |

S1, S2 and S3 together discharge AC5: the boundary values 1, 9, 10, 49 and 50 each appear in the band whose result the criterion states, and each band's result is also pinned at one interior value so a band that returned the right answer only at its edges would still be caught. S4 covers the invalid region at its boundary (0, the largest invalid value) and beyond it.

## Band-transition invariant

| ID | Scenario | Expected result | Check | Evidence |
| --- | --- | --- | --- | --- |
| S5 | The band changes exactly at 10 and at 50 and nowhere else between 1 and 60 | `band_for_seats(n) != band_for_seats(n - 1)` holds only for n in {10, 50} | `./run-checks.sh` | Red and green run output for `test_band_changes_only_at_the_stated_boundaries` |

S5 states the boundary placement as a property rather than as a list of points. An off-by-one in either comparison moves a transition and fails this test even if the per-band tables were written to match the defect.

## Regression scope

The repository contains no tests at the approved starting revision (`./run-checks.sh` reports `NO TESTS RAN`, exit code 5), so there is no pre-existing behavior for this item to preserve. `src/beta/` and `tests/test_beta_slugs.py` belong to a concurrent work item and are outside this item's scope; `shared/contract.txt` is reserved and unmodified. The full `./run-checks.sh` discovery run is the regression check: it proves this item's tests pass and that nothing else in `tests/` broke.

## Red and green evidence

Each scenario is written as a test and observed failing against the unimplemented stub before `band_for_seats` is implemented. The stub raises `NotImplementedError`, so every scenario errors with that exception, including S4 — `NotImplementedError` is not a `ValueError`, so the `assertRaises(ValueError)` assertion fails for the intended reason rather than passing accidentally. The same tests are then rerun unchanged against the implementation and observed passing.

## Out of scope

The contract states behavior only for seat counts, which the acceptance criteria express as integer quantities. It says nothing about non-integer inputs — floats, strings, `None` — so this plan neither specifies nor tests behavior for them, and the implementation adds no type validation. That gap is recorded here as unspecified contract rather than filled by implementer judgment.
