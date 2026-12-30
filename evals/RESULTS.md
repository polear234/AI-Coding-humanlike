# Evaluation notes — iteration 1

Date: 2026-12-30. Model for all six runs: `workbuddy-global/deepseek-v4.1-flash`.
Three tasks, one with-skill run and one baseline run per task. Baseline agents were told
not to read this skill or its workspace. With-skill agents read `SKILL.md` and followed it.
The prompts are in [evals.json](evals.json); outputs and the official skill-creator review
artifact live in the sibling `AI-Coding-humanlike-workspace/iteration-1/` directory and are
not shipped in this skill.

## Result

| Task | Behavior checks | With skill | Baseline |
|---|---|---|---|
| Python `backoff.py` from scratch | 33/33 with skill, 33/33 baseline | **5/5** | 3/5 |
| JavaScript `retry.cjs` from scratch | 20/20 with skill, 20/20 baseline | **5/5** | 5/5 |
| Humanize existing `slugify.py` | 20/20 with skill, 20/20 baseline; AST unchanged | **5/5** | 4/5 |
| **Mean rubric pass rate** | — | **100%** | **80%** |

These are small, single-run style evaluations, not a statistically meaningful benchmark.
The baseline model already produced unusually human comments because the user prompt itself
explicitly asked for them. On the JavaScript task it matched every rubric item on its own.
The skill made the biggest difference in consistency: all three with-skill outputs stayed
green on behavior while including the requested seasoned profanity and a harmless editorial
slip, and none leaked roughness into runtime strings.

## What each with-skill output did

- **Python `backoff.py`** — 33 behavior checks passed. Two comments, including a `妈的`
  aside about `ms` versus `m`; one Chinese homophone slip (`别在睡了`). Exception messages
  remained ordinary English strings.
- **JavaScript `retry.cjs`** — 20 async behavior checks passed. A frustrated upstream
  comment containing `shit`, a misspelling (`Probaly`), and a second precise note about the
  `0 * Infinity` edge case. Thrown messages and exported API names stayed clean.
- **`slugify.py`** — 20 behavioral comparisons matched the original, including exception
  types and messages; AST after removing docstrings was identical. The generated template
  prose became nine specific comments (including `妈的` about Chinese titles being erased
  by the ASCII-only pipeline) and one repeated-character slip (`到到底`). No executable
  statement changed.

## Review and next step

The official `skill-creator` `aggregate_benchmark.py` produced 100% with-skill versus 80%
baseline on the six grading files; the static `eval-viewer` page was generated for human
review. Timing/token fields were not captured from the subagent notifications, so they are
intentionally not reported here. No behavior failure or runtime-string leak appeared in any
with-skill run. No second iteration was needed for this release; future changes should add
more languages and multi-run variance checks rather than overfit these three prompts.
