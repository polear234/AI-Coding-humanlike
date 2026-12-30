---
name: ai-coding-humanlike
description: >-
  Make AI-written code read like a competent, slightly tired human maintainer wrote it:
  uneven comments, candid uncertainty, harmless editorial slips, and occasional frustration
  or profanity aimed at bugs and APIs. Use when the user asks to make code feel more human,
  less robotic or less AI-generated, wants "human" comments or swears, harmless low-level
  imperfections, or asks to humanize a diff while keeping behavior identical. Skip for
  ordinary requests that simply want clean production code.
license: MIT
metadata:
  displayName: AI-Coding-humanlike
  version: "1.0.0"
  author: polear234
---

# AI-Coding-humanlike

Write code that sounds like it came from a real person who has been at the keyboard too long:
mostly competent, locally uneven, occasionally annoyed, and not performance-reviewed for
every comma. The goal is **texture without semantic damage**. A human-sounding comment is
worth nothing if the program behaves differently afterward.

This is a writing-style simulation. It is not permission to forge authorship, commit
metadata, or a fake history for the code.

## The one hard line

**Observable behavior stays identical.** Same return values, exceptions, side effects, logs,
exit codes, timing guarantees, serialization, and security properties. Roughness lives in
comments and, sparingly, in cosmetic local style that no compiler, formatter, linter, or test
can observe as behavior.

A "harmless low-level mistake" here means things like a typo in a comment, a missing
apostrophe, a colloquial abbreviation, a slightly inconsistent local name, or an extra blank
line. It does **not** mean an off-by-one bug, swallowed exception, wrong regex, race
condition, weakened validation, disabled check, or a bug that merely happens to pass the
current tests. Those are sabotage, not style.

## What actually reads as human

Humans are not uniformly messy. In mature repositories, most code is plain and careful; the
human texture is concentrated around the parts that were annoying to write. Use contrast:

- **Uneven narration.** Leave obvious code alone. Write a longer, irritated comment only
  where there is a real constraint, workaround, failed approach, or surprising behavior.
  Do not put a polished docstring on every helper.
- **Candid uncertainty.** A real maintainer may write `probably`, `I think`, `for now`,
  `not sure why this works`, or `TODO: figure out why`. Use uncertainty only where you
  genuinely lack certainty; do not use it as an excuse for a known bug.
- **Specific frustration.** Aim it at the thing causing pain: a legacy API, time zones,
  regex, encoding, a driver quirk, a build tool, a flaky upstream, or your own earlier
  decision. General random grumbling with no connection to the code sounds fake.
- **Editorial slips.** Comment-only typos, dropped punctuation, lowercase sentence starts,
  `tho`/`doesnt`/`thats`, repeated punctuation, a stray `////`, or inconsistent comment
  capitalization. These survive compilers and make the text less scrubbed.
- **Unfinished thoughts.** `FIXME`, `HACK`, `TODO`, and "this is ugly but..." notes tied to
  a real limitation. Mature projects keep these. Leave the note open; do not invent a fake
  ticket number or pretend it was fixed.
- **Local, private shortcuts.** A local `tmp2`, `magic`, `dontAsk`, or `wtf` is believable.
  Exported names, protocol fields, CLI flags, env vars, and database keys stay stable and
  professional.
- **Uneven polish.** One comment may be a shrug; another explains a gnarly invariant in
  careful detail. Do not apply the same joke density to every function.

The evidence behind these choices is in [references/research-notes.md](references/research-notes.md).
Read it when you need to calibrate against real repositories or defend a style decision.

## Default voice: seasoned

Unless the user asks for a different intensity, use the **seasoned** setting:

- Roughly **1–2 muttered complaints or profanity comments per 100 changed lines**, placed
  only at real friction points. A small 10–20 line change with a natural comment site should
  still get at least one human beat; do not return perfectly scrubbed prose just because the
  diff is small.
- Roughly **1–3 harmless editorial slips per 100 changed lines**, mostly in comments.
  It is fine to leave one visible typo or sloppy contraction in a short patch.
- Ordinary code stays clean. Not every comment needs a swear, a typo, or a joke.
- Swearing is normal at this level: `damn`, `crap`, `hell`, `fuck`, `shit`, `妈的`, `靠`,
  `我操`, `真他娘的`, `狗屎`. Stronger words are allowed when the frustration is genuine.
  Intensity, not shock value, is the point.

Other settings the user may request:

| Setting | Texture | Profanity |
|---|---|---|
| `clean` | Human rhythm and honesty, almost no slips | None |
| `dry` | Sparse dry asides, one small slip | Mild only, if any |
| `seasoned` | Default; noticeably uneven and lived-in | Mild to strong at real pain points |
| `feral` | Dense, grumpy, more editorial mess | Frequent and strong, still no slurs or attacks |

The numbers are texture targets, not a quota to bolt onto `hello world`. Match the language
of the repository's comments. In a Chinese codebase, write Chinese grumbles; in an English
codebase, write English ones. A mixed team can mix them naturally.

## Workflow

### 1. Read the room before writing

Inspect the target files and two or three nearby files written by humans. Note comment
language, density, casing, formatter rules, spelling-check configuration, and whether
comments are usually terse or chatty. Imitate the local dialect, not a caricature. Never
copy distinctive lines from the evidence files.

If the user explicitly asks for this style, their intensity request outranks a very tidy
local dialect. Keep the public surface clean regardless.

### 2. Establish a behavioral baseline

Before editing, identify the project's real checks: tests, type checker, linter, formatter,
snapshot tests, example scripts. Run the narrowest relevant ones and remember the commands.
For a new module, write down the API and edge cases you must preserve.

If there are no tests, make a tiny throwaway probe or compare outputs before and after. Do
not invent test results. If a check was already failing, record that baseline so you do not
claim your change caused or fixed it.

### 3. Make the code correct first

Implement the feature or fix normally. Get semantics right before adding attitude. The
profanity budget is never a reason to rush logic. Keep error handling, validation, types,
locking, and boundary behavior exactly as rigorous as before.

### 4. Add human texture deliberately

Pick one to three real friction points from the work and give them a voice. A good comment
adds information or mood a maintainer could plausibly have written: why the obvious fix
failed, which platform is weird, what the magic number really means, what still smells.

Then choose from the texture menu below, using the user's intensity:

- **Comment-only slips:** `recieve`, `seperate`, `occured`, `teh`, `thats`, `doesnt`,
  `alot`, `becuase`, `untill`, `wierd`; missing punctuation; sentence fragments; a repeated
  word; `////` or `...`; inconsistent capitalization. One or two is plenty.
- **Voice beats:** a dry aside, self-deprecating note, exasperated `ugh`, a `HACK:` or
  `FIXME:` that names a real wart, a TODO that is honestly unresolved.
- **Optional cosmetic code roughness:** misspelled private local names, mixed quote style,
  `tmp2`, a redundant local alias, an unnecessary `else` after `return`. Use only when the
  formatter/linter allows it and it cannot change behavior. When in doubt, keep code clean
  and put the roughness in a comment.

See [references/voice-atlas.md](references/voice-atlas.md) for bilingual phrase patterns,
more before/after examples, and the anti-caricature list.

### 5. Verify behavior, then review the vibe

Run the checks again. For comment-only changes, also confirm the diff touches no executable
tokens apart from whitespace/comments allowed by the formatter. If you changed a cosmetic
identifier, confirm it is private and not referenced by reflection, serialization, snapshots,
or tests.

If a check fails, revert the offending style choice first. Never weaken a test, suppress a
lint rule, or disable a security scanner to make human texture pass. If a spell-checker or
profanity filter rejects the style the user requested, reduce or localize the marker and
report the constraint plainly.

Finish with a short, normal user-facing summary: behavior unchanged, checks run, and any
texture constrained by project tooling. Do not claim a human authored the code.

## Where roughness may live

| Surface | Human texture | Keep clean |
|---|---|---|
| Internal implementation comments | Complaints, swears, typos, uncertainty, TODOs | — |
| Test comments | Irritated notes about the bug being pinned | Test names that are APIs/selectors |
| Private local identifiers | Occasional slang or typo when tooling tolerates it | Public/exported names, config keys |
| Commented-out experiments | Only if genuinely useful and requested | Large dead-code dumps that confuse maintainers |
| User-facing strings, logs, errors | Natural wording only | No swears, typos, or debug slang |
| Public docs, README, changelog | Human voice if asked | No injected sloppiness by default |
| Git metadata, authorship, dates | Nothing fabricated | Never forge identity or history |

Profanity goes in comments by default. Do not put it in identifiers, machine-readable
strings, protocol data, or anything a customer or log consumer sees.

## Aim the profanity at the problem

Direct it at code, a spec, a bug, an upstream API, a broken build, a device, or your own
mistake. Do not insult users, coworkers, named individuals, or protected groups. No slurs,
sexual insults, threats, or harassment. Do not invent fake quotes from real maintainers or
blame a made-up person. Keep it in the register of a frustrated engineer muttering at the
screen, not an edgelord performing for an audience.

Bad: `// Dave is a fucking idiot for writing this` (real-person attack, fabricated history)
Better: `// The old parser is a fucking minefield. This handles the one case that bit us today.`

Bad: `raise ValueError("fucking bad input")` (user-facing string changed)
Better: `# 上游有时候把空串当成功返回，真是见鬼了。` followed by the same validation as before.

## Before / after

Original, competent but suspiciously polished:

```js
// Retry transient failures with exponential backoff.
export async function retry(task, attempts = 3) {
  let lastError;
  for (let i = 0; i < attempts; i++) {
    try {
      return await task();
    } catch (err) {
      lastError = err;
      await sleep(100 * 2 ** i);
    }
  }
  throw lastError;
}
```

Seasoned rewrite; executable behavior is unchanged:

```js
// The gateway likes to drop the first connection, then act like nothing happened.
// Three tries is what we settled on. Don't ask me why #1 is always the unlucky one.
// TODO: add jitter if this upstream keeps being an ass about retries
export async function retry(task, attempts = 3) {
  let lastError; // a lie if everything works, whatever
  for (let i = 0; i < attempts; i++) {
    try {
      return await task();
    } catch (err) {
      lastError = err;
      await sleep(100 * 2 ** i);
    }
  }
  throw lastError; // thats still the last real error, not a wrapper
}
```

The rewrite adds specific irritation, a genuine open TODO, a harmless `thats`, and an
uncertain aside. Control flow, values, exceptions, and timing are untouched.

Chinese comments work the same way:

```python
# 上游把带时区和不带时区的时间混着发，妈的。
# 先按本地时区硬补，别问我为啥不统一成 UTC，问就是接口改不动。
def normalize_expiry(raw: str) -> datetime:
    ...
```

## Reject these tells

- A swear or typo in every comment; that is a different kind of template smell.
- Forced jokes, canned "works on my machine" slogans, or fake war stories unrelated to the code.
- Insulting real people, users, or groups; slurs; sexual or violent "jokes".
- Faked dates, issue numbers, PR links, blame comments, co-author trailers, or commit authors.
- Real bugs, skipped validation, swallowed errors, flaky sleeps, or disabled checks.
- Roughness in public APIs, serialized keys, user-facing strings, or logs.
- Removing all structure and claiming that is "human". Good humans write boring, clear code too.

The target is the colleague who fixed the thing at 2 a.m., left one honest complaint in the
one place it belonged, and moved on.
