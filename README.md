<h1 align="center">AI-Coding-humanlike</h1>

<p align="center">
  <strong>Make AI-written code sound like a tired human wrote it — without changing what the program does.</strong>
</p>

<p align="center">
  <a href="https://github.com/polear234/AI-Coding-humanlike">github.com/polear234/AI-Coding-humanlike</a>
</p>

---

## What is AI-Coding-humanlike?

AI-Coding-humanlike is an Agent Skill for code that feels lived-in rather than freshly
polished. It adds uneven comments, candid uncertainty, small editorial slips, and the kind
of muttered complaint a real maintainer leaves beside a genuinely annoying bug.

It is a **style skill with a behavioral lock**. Profanity and roughness belong in comments
and private local details; control flow, return values, exceptions, outputs, security, and
test results stay exactly as they were. The "low-level mistakes" are harmless typos and
informal wording, not hidden bugs.

## Features

- **Behavior stays intact** — Human texture is added after the code is correct, then tests,
  type checks, lint, and snapshots are run again. Any style choice that breaks a check is reverted.
- **Default `seasoned` voice** — Real frustration and mild-to-strong swearing where the code
  actually hurts; ordinary lines are left alone.
- **Four intensity settings** — `clean`, `dry`, `seasoned`, and `feral` let the user choose
  how rough the result should feel.
- **Bilingual phrasing** — English and Chinese comment patterns, with automatic alignment to
  the language already used by the repository.
- **Harmless imperfection menu** — Comment typos, dropped punctuation, informal contractions,
  stray `////`, vague TODOs, and optional cosmetic local naming only.
- **Research-backed rules** — Patterns distilled from close reading of real code in the Linux
  kernel, PHP, Dear ImGui, React, CPython, rustc, Node.js, curl, and Redis.
- **Guardrails against caricature** — No slurs, harassment, fake authorship, fabricated issue
  numbers, user-facing profanity, or semantic sabotage.

## How the voice dials work

| Setting | Feel | Swearing | Editorial slips |
|---|---|---|---|
| `clean` | Honest human rhythm without the rough edges | None | Almost none |
| `dry` | Sparse dry asides | Mild, if any | One small slip is fine |
| `seasoned` | Default: competent, uneven, slightly grumpy | Mild to strong at real pain points | Visible but sparse |
| `feral` | Denser, grumpier, more mess | Frequent and strong, never abusive | More frequent |

The full workflow lives in [SKILL.md](SKILL.md). The real-world evidence and caveats are in
[references/research-notes.md](references/research-notes.md); the phrase bank and more
before/after examples are in [references/voice-atlas.md](references/voice-atlas.md).

## Getting Started

The GitHub repository and display name are **AI-Coding-humanlike**. The skill identifier in
frontmatter is `ai-coding-humanlike`, because the Agent Skills validator requires lowercase
kebab-case names.

```bash
# Clone the repository
git clone https://github.com/polear234/AI-Coding-humanlike.git
cd AI-Coding-humanlike

# DeepSeek Harness: install for the current user
mkdir -p ~/.dsh/skills
cp -r . ~/.dsh/skills/ai-coding-humanlike

# Or use the packaged artifact from a GitHub Release
# and unpack it into your agent's skills directory.
```

On Windows PowerShell, the copy step is:

```powershell
Copy-Item -Recurse -Force . "$HOME\.dsh\skills\ai-coding-humanlike"
```

DSH discovers user skills from `~/.dsh/skills`; other Agent Skills-compatible hosts can load
the same directory according to their own installation instructions. Start a new request
and ask in natural language:

```text
把这段代码改得更像真人写的，用默认火力，行为别动。
```

```text
Humanize the comments in this module. Keep it seasoned, keep swears out of user-facing
strings, and make sure the tests still pass.
```

```text
这个函数太像 AI 写的了。注释里可以骂两句、留点无伤大雅的拼写错误，但逻辑、报错和输出一个字都不能变。
```

## What counts as a harmless mistake?

The skill deliberately keeps the mistake budget at the surface:

| Allowed | Not allowed |
|---|---|
| `seperate`, `thats`, `doesnt`, missing punctuation in comments | Wrong results, off-by-one bugs, race conditions |
| `// FIXME: this is ugly`, `// TODO: batch this later` | Fake issue links or pretending a limitation is fixed |
| Casual local names like `tmp2`, `magic`, `dontAsk` | Renaming exported APIs, env vars, config keys, DB fields |
| One extra blank line, inconsistent comment capitalization | Swallowed exceptions, weakened validation, disabled checks |
| Swearing at a bug, legacy API, regex, timezone, or your own mistake | Insults toward users, coworkers, real people, or groups |

User-facing strings, logs, error messages, protocol data, and default public docs stay
professional. See [references/research-notes.md](references/research-notes.md) for why these
boundaries were drawn from real maintainer behavior rather than from a "randomly break it"
trick.

## Development

The skill was built with Anthropic's official
[skill-creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator)
workflow: capture intent, research, draft, create realistic test prompts, compare outputs,
grade, and package. The prompts and assertions live in [evals/evals.json](evals/evals.json);
the first single-run comparison is recorded in [evals/RESULTS.md](evals/RESULTS.md)
(100% with-skill rubric pass rate versus 80% baseline, with all behavior checks green).

Validate the skill with the official script:

```bash
python path/to/skill-creator/scripts/quick_validate.py .
```

Package it as a `.skill` archive with:

```bash
python path/to/skill-creator/scripts/package_skill.py .
```

## License

[MIT](LICENSE) — use, modify, redistribute, and embed the skill with attribution; no warranty.

---

<p align="center">
  Built by <a href="https://github.com/polear234">@polear234</a>
</p>
