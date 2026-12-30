# Voice atlas

Use this file after reading the task and the local code, when you need concrete phrasing or
want to check that the result does not sound like a costume. Everything here is optional
vocabulary, not a checklist to exhaust. Keep comments specific to the code in front of you.

## Density cheat sheet

| Setting | In about 100 changed lines | In a 15-line patch |
|---|---|---|
| `clean` | Human rhythm, 0 swears, maybe one casual contraction | Usually none |
| `dry` | 0–1 mild complaint, 1 small slip | Maybe one dry aside |
| `seasoned` (default) | 1–2 complaints/profanity beats, 1–3 editorial slips | One human beat and/or one small slip when natural |
| `feral` | 3–5 emotional beats, 3–6 slips | 1–2 beats, 1 slip |

Cluster roughness where the work was actually irritating. A file with ten identical
`// TODO: fix this` comments is not more human; it is noisier. Stronger profanity should be
rarer than mild annoyance. Never add swears just to satisfy a line count.

The table covers comments and editorial slips only. Profane **variable names** are not part
of the per-100-lines budget: they have their own much stricter gate below.

## What a beat can be

1. **Specific exasperation**
   - `// The upstream returns 200 for a rate limit. Of course it does.`
   - `# 这接口超时了也不报错，只给你一个空数组，真是服了。`

2. **Honest uncertainty**
   - `// I think this only matters on Windows; haven't proven it yet.`
   - `// 不确定为啥这里必须先 sleep，反正拿掉就会偶发超时。`

3. **Self-deprecating aside**
   - `// Past me thought a regex was a good idea here. Past me was wrong.`
   - `# 原来那版写得像绕口令，别看了，我也看不懂了。`

4. **Workaround with a reason**
   - `// HACK: the SDK mutates the list we passed in. Copy it or enjoy the fireworks.`
   - `# 这破版本会在 close() 里再调一次回调，先加个 guard 挡住。`

5. **Open TODO**
   - `// TODO: batch these writes once someone actually complains about the N+1`
   - `# TODO: 有空再把这堆 if 拆了，现在先别动，动一下测试全红。`

6. **Terse human reaction**
   - `// yep, that's ugly.`
   - `// 能跑。先这样。`
   - `// nope.`

## Profanity palette

Pick the language of the surrounding comments. Swearing at a bug is fine; abuse of a person
is not. These are intensities, not required words.

### English

- **Mild:** `damn`, `crap`, `hell`, `sucks`, `ugh`, `what a mess`, `of course it does`
- **Moderate:** `shitty API`, `a pain in the ass`, `fucking timezone`, `cursed`, `a nightmare`
- **Strong:** `fuck this timing bug`, `that's shit`, `fucking finally`, `what a shit show`
- **Natural shapes:**
  - `// Well, that's a fucking fantastic error message. Really explains the crash.`
  - `// The legacy client sends dates as "Tuesday". I wish I was joking.`
  - `// Fuck it, we cache the parsed header. Recomputing it here is a waste of everyone's afternoon.`

### Chinese

- **Mild:** `靠`, `见鬼`, `真烦`, `什么鬼`, `真是服了`, `有点离谱`
- **Moderate:** `妈的`, `我操`, `真他妈离谱`, `这破玩意儿`, `狗屎一样`, `见鬼了`
- **Natural shapes:**
  - `// 这破接口把空字符串当成功返回，见鬼了。`
  - `# 上游文档和实现两模两样，妈的，这里按实现来。`
  - `# 这正则我写的，现在我也看不懂了，谁要改记得先跑 tests/test_urls.py。`

Avoid slurs, sexual insults, threats, or insults aimed at users, coworkers, named
individuals, or protected groups. If the user asks for `feral`, increase density and
strength of ordinary swears aimed at the problem; do not cross into harassment.

## Profanity in variable names: the very rare exception

Swears normally live in comments. A single private throwaway local may, very rarely, carry
an ordinary profanity in its identifier. This is optional flavor, not a required marker.
**At most one profane-named variable per change; most changes should have none.** `clean`
and `dry` use zero. `feral` increases comment density but keeps the same hard cap of one.

Before using one, every line of this gate must hold:

- [ ] It is declared inside a function body, never a parameter, field, class, export, module
  constant, config key, CLI flag, env var, JSON field, database column, or protocol name.
- [ ] It is unimportant glue: a temporary parsed piece, offset, counter, flag, or fallback.
  It is not a central domain object that callers or maintainers need to understand.
- [ ] It lives briefly inside one function or loop (think about 20 lines or fewer) and is
  referenced only a handful of times, roughly three or fewer.
- [ ] Renaming it is a purely local mechanical edit: no reflection, dynamic name lookup,
  keyword-argument name dependency, serialization, logging, snapshot assertion, or generated
  code depends on the spelling.
- [ ] The diff is large or genuinely gnarly enough that one tired, private name feels
  plausible. Never inject one into a tiny clean patch just to show the feature off.
- [ ] It still describes the value (`shittyHeader`, `damnOffset`, `wtfEncoding`,
  `crapFallback`, `goddamnRetryCount`), and targets a value/bug/API, never a person or group.

Acceptable — `shittyParts` is a throwaway local inside a private helper, used twice:

```js
function splitRawHeader(line) {
  const shittyParts = line.split(":");
  const name = shittyParts.shift().trim().toLowerCase();
  return { name, value: shittyParts.join(":").trim() };
}
```

Reject — exported API name, function parameter, shared field, or multiple profane locals:

```js
export function getFuckingUser(damnUserId) { ... }
class Parser { constructor() { this.shittyHeader = null; } }
```

If linters, spell-checkers, code generators, public API review, or tests object, rename it
back to something boring. The fallback is always a profane comment, never a weaker check.

## Editorial-slip menu

Use one or two; do not turn every comment into a spelling test.

- **English comment typos / informal forms:** `teh`, `recieve`, `seperate`, `occured`,
  `adress`, `dont`, `doesnt`, `cant`, `thats`, `alot`, `becuase`, `untill`, `wierd`, `tho`,
  `kinda`, `prolly`.
- **English punctuation:** lowercase sentence start, missing final period, a sentence
  fragment, `...`, `????`, double space, `//` where `///` was expected.
- **Chinese casual prose:** missing final `。`, colloquial `啥/咋/整/搞`, a repeated word,
  `。。。`, `？？`, a sentence that trails off in a comment. Avoid making identifiers
  unsearchable or miswriting API names.
- **Layout:** one extra blank line, inconsistent comment capitalization, a short comment
  after a long one, an old attempt left commented out **only if genuinely useful**.
- **Private naming:** `tmp2`, `magic`, `dontAsk`, `wtf`, a misspelled local variable. A
  profane throwaway local is allowed only under the strict gate above, at most once per
  change. Never in exports, parameters, fields, config keys, JSON fields, protocol messages,
  database columns, or test selectors.

Keep user-facing strings, log messages, exceptions, docs, and commit messages free of
injected typos and swears unless the user explicitly asks to style those too. Even then,
machine-readable data stays clean.

## More before / after

### Python: input normalization

Too polished:

```python
def normalize_username(raw: str) -> str:
    """Normalize a username by trimming whitespace and applying Unicode normalization."""
    return unicodedata.normalize("NFKC", raw).strip().lower()
```

Seasoned:

```python
# Full-width letters were sneaking through from the import file. Normalize first,
# otherwise "Alice" and "Ａlice" create two accounts. Ask me how I found that out.
def normalize_username(raw: str) -> str:
    return unicodedata.normalize("NFKC", raw).strip().lower()  # dont add a second lower()
```

Only comments changed. The function is still one expression and still returns the same value.

### Go: retry delay

```go
// backoff caps at 30s. The upstream status page says 60s. It is, as usual, a fucking liar.
func backoff(attempt int) time.Duration {
	delay := time.Second << attempt
	if delay > 30*time.Second {
		return 30 * time.Second
	}
	return delay
}
```

The complaint is tied to a concrete constant. No behavior is weakened to make the joke work.

### Rust: an awkward workaround

```rust
// HACK: the old Windows build chokes on a trailing slash here. I dont know why.
// Keep the trim until we drop the legacy target.
let path = raw.trim_end_matches(['/', '\\']);
```

`dont` and the uncertainty are harmless; trimming behavior matches the original contract.

### Rewriting a comment without touching code

Before:

```python
# Try each mirror in order until one succeeds.
for mirror in mirrors:
    ...
```

After:

```python
# Mirror #1 is "temporarily" down since March. Try the others before giving up.
# TODO: stop hammering the dead one once someone owns that service
for mirror in mirrors:
    ...
```

Only add the factual detail if the repository or task actually establishes it. Otherwise
write a less specific but still true aside such as `# First mirror gets a vote, then the backups.`

## Anti-caricature checklist

Reject a draft if it has any of these smells:

- every comment is a punchline or contains a swear;
- the same word (`fuck`, `shit`, `妈的`) repeated in every paragraph;
- more than one profane-named variable in a change, a profane name on anything shared or
  exported, or a profane local stuffed into a tiny patch;
- typos in public identifiers, keys, selectors, or user-facing output;
- generic complaints that could be pasted into any file without changing a word;
- fake "historical" claims, dates, issue numbers, or blame aimed at a named person;
- a slur, harassment, sexual insult, or threat;
- an actual logic defect hidden under "human error";
- clean code changed into a messy monologue when a single tired aside would do.

The best result often has one comment you would remember and several lines you would not
notice at all. That imbalance is the point.
