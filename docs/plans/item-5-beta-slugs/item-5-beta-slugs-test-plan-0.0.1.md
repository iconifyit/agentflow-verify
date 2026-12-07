# item-5 Beta slug normalization — test plan 0.0.1

Work item: item-5 (workstream ws-02). Branch `agentflow/item-5`. Base revision `857ce85b03a42559917952ade1a2e00b5fda5170`.

Component under test: `src/beta/slugs.py`, public contract `normalize(title) -> str`.

Check command: `./run-checks.sh` from the repository root.

Test artifact: `tests/test_beta_slugs.py`.

## Contract under test

`normalize` applies four transformations in a forced order, then validates the result.

1. Lowercase the title.
2. Replace each run of whitespace or underscores with a single hyphen.
3. Drop every character outside `[a-z0-9-]`.
4. Strip hyphens from both ends.
5. Reject an empty result with `ValueError`.

The order of steps 1-3 is forced by the contract rather than chosen. Lowercasing must precede the drop step or every uppercase letter would be discarded. Separator conversion must precede the drop step or whitespace and underscores would be discarded instead of becoming hyphens.

## Coverage map

| # | Acceptance criterion | Scenario | Expected result | Check | Evidence |
| --- | --- | --- | --- | --- | --- |
| AC1 | `"Hello World"` returns `"hello-world"` | Two capitalized words separated by one space | `"hello-world"` | `test_normalizes_a_two_word_title` | Red: `NotImplementedError`. Green: pass. |
| AC2 | Underscores and runs of whitespace each collapse to a single hyphen | Single underscore, run of underscores, single space, run of spaces, tab and newline mixed into one run, mixed underscore-and-space run | One hyphen per run | `test_separator_runs_collapse_to_one_hyphen` | Red: `NotImplementedError`. Green: pass. |
| AC3 | Characters outside `[a-z0-9-]` are dropped after lowercasing | Punctuation adjacent to words, non-ASCII letters, digits retained, uppercase letters retained through lowercasing | Disallowed characters absent, letters and digits retained | `test_disallowed_characters_are_dropped_after_lowercasing` | Red: `NotImplementedError`. Green: pass. |
| AC4 | Leading and trailing hyphens are removed | Surrounding whitespace, a literal leading and trailing hyphen, and both together | No leading or trailing hyphen | `test_leading_and_trailing_hyphens_are_removed` | Red: `NotImplementedError`. Green: pass. |
| AC5 | A title that normalizes to an empty string raises `ValueError` | Empty string, whitespace only, underscores only, hyphens only, punctuation only, non-ASCII only | `ValueError` | `test_empty_result_is_rejected` | Red: `NotImplementedError` (not a `ValueError`). Green: pass. |
| INV1 | Output character class | Every slug produced from a valid title | Matches `^[a-z0-9-]+$` with no leading or trailing hyphen | `test_slug_character_class_invariant` | Red: `NotImplementedError`. Green: pass. |
| INV2 | Idempotence | A slug normalized a second time | Unchanged | `test_normalization_is_idempotent` | Red: `NotImplementedError`. Green: pass. |

## Boundary and failure cases

AC3 is exercised with a character that is disallowed only before lowercasing. `"ABC123"` returns `"abc123"`; an implementation that dropped before lowercasing would return `"123"` and fail. This distinguishes the two possible orderings rather than merely confirming that punctuation disappears.

AC5 is the component's only failure path. It is exercised across six input classes that all reduce to an empty slug by different routes: nothing to normalize, separators only, hyphens only, disallowed ASCII only, and disallowed non-ASCII only.

Whitespace coverage includes tab and newline, not only the space character, because the contract says "whitespace" rather than "spaces".

## Invariants

INV1 states the output contract directly. Any character surviving into a slug must be in `[a-z0-9-]`, and no slug may begin or end with a hyphen. It is asserted as a property across the full set of valid fixtures rather than per-case, so a future implementation change that leaks a character cannot pass on the specific values the other tests happen to use.

INV2 states that `normalize` is a normalizer. A slug fed back through it is already in normal form and must come out unchanged. A function that is not idempotent is not normalizing.

## Unspecified behavior, deliberately not asserted

The contract does not say that runs of hyphens collapse. Under the forced order above, a hyphen that survives from the input sits beside hyphens produced from the separators around it, so `"Part 1 - Intro"` becomes `"part-1---intro"` and `"A & B"` becomes `"a--b"`.

No test pins these results. Asserting them would commit the component to behavior the acceptance criteria do not establish, and asserting the collapsed form would require implementing a transformation the criteria do not authorize. The fixtures for AC3 avoid inputs that straddle this gap. The gap is reported to the Orchestrator as an open contract question.

## Regression scope

The component is new behavior replacing a stub that raised `NotImplementedError`, so there is no prior behavior of `normalize` to preserve.

`src/alpha/` and `tests/test_alpha_rates.py` belong to a concurrent work item and are not touched. The full `./run-checks.sh` run is the regression check for the repository: it discovers every test under `tests/`, so any effect of this change on another component's tests would surface there.

## Revisions

| Version | Change |
| --- | --- |
| 0.0.1 | Initial plan, saved before any implementation or test code. |
