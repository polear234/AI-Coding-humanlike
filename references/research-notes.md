# Field notes: what human-written code actually looks like

Research date: 2026-12-30. This is an exploratory reading of mature, widely used GitHub
repositories, not a prevalence study. The goal was to ground the skill in observable
maintainer habits rather than in a cartoon of "messy humans".

## Method and limits

I fetched 18 source files from 9 long-lived repositories: `torvalds/linux`,
`php/php-src`, `ocornut/imgui`, `facebook/react`, `python/cpython`, `rust-lang/rust`,
`nodejs/node`, `curl/curl`, and `redis/redis`. File selection was purposive: a few files
were located with GitHub code search for emotional/workaround language, and a few more were
convenience samples of central implementation files. It is neither random nor large enough
to estimate how often humans swear. Short quotes below are attributed to their repositories
and included only as evidence about register.

The strong examples came from Linux, PHP, and Dear ImGui. Many sampled files were mostly
straightforward and polite; a simple marker scan returned zero `TODO`/`FIXME`/`HACK`/`XXX`/
`NOTE`/`BUG` tokens in `curl/curl`'s `lib/url.c` and many ordinary comments elsewhere. That
absence matters as much as the profanity: **human code is uneven, not uniformly rough.**

## Verified examples

Line numbers are for the linked revisions and were checked against downloaded raw files.
Profanity is quoted verbatim because it is the phenomenon under study.

### Linux kernel — blunt frustration around genuinely hard correctness problems

- [`net/rxrpc/rtt.c:118-122`](https://github.com/torvalds/linux/blob/f69035c81d74357401522b7e4275fa6d7f482a85/net/rxrpc/rtt.c#L118-L122),
  in an RTO calculation:

  > `all the algo is pure shit and should be replaced`
  > `with correct one. It is exactly, which we pretend to do.`

  The swear is attached to an algorithmic doubt, not sprayed at a person. The surrounding
  code is still part of a production kernel.

- [`fs/jffs2/dir.c:856`](https://github.com/torvalds/linux/blob/f69035c81d74357401522b7e4275fa6d7f482a85/fs/jffs2/dir.c#L855-L857),
  inside an error path:

  > `/* Oh shit. We really ought to make a single node which can do both atomically */`

  A short emotional reaction immediately followed by the real engineering limitation.

- [`include/linux/fb.h:520`](https://github.com/torvalds/linux/blob/f69035c81d74357401522b7e4275fa6d7f482a85/include/linux/fb.h#L516-L521)
  contains the internal macro name `STUPID_ACCELF_TEXT_SHIT`, preceded by a comment saying
  the interface is being left broken "for now". Rough language can leak into private names,
  but this skill keeps exported APIs and serialized names clean.

- [`fs/hpfs/hpfs.h:313-317`](https://github.com/torvalds/linux/blob/f69035c81d74357401522b7e4275fa6d7f482a85/fs/hpfs/hpfs.h#L308-L317)
  has `has_xtd_perm /* ... (???) */` and:

  > `/* ?? some EA has NEEDEA set`
  > `   I have no idea why this is`
  > `   interesting in a dir entry */`

- [`arch/um/os-Linux/main.c:162-165`](https://github.com/torvalds/linux/blob/f69035c81d74357401522b7e4275fa6d7f482a85/arch/um/os-Linux/main.c#L162-L165):

  > `Disable SIGPROF - I have no idea why libc doesn't do this or turn`
  > `off the profiling time, but UML dies with a SIGPROF just before`
  > `exiting when profiling is active.`

  Honest uncertainty plus a concrete observation. The comment does not pretend to know more
  than the author does.

### PHP — profanity beside a TODO, not instead of the code

- [`sapi/cli/php_http_parser.c:1459`](https://github.com/php/php-src/blob/f1d9a238f99e052ac6b64fd94a98c43c915f01e0/sapi/cli/php_http_parser.c#L1456-L1461):

  > `/* just ignore this shit. TODO check for overflow */`

  This is a real shortcut note in a mature project. The skill borrows the register
  (exasperation plus an open TODO), **not** the missing overflow check. Behavior and
  validation remain as rigorous as the original task requires.

### Dear ImGui — uncertain, conversational, unfinished, and unevenly polished

At [`ocornut/imgui@34e18a4`](https://github.com/ocornut/imgui/tree/34e18a4b854a19f7fe8bb4e1185d3e332ab0950f),
`imgui_tables.cpp` and `imgui.cpp` mix precise invariants with very casual self-talk:

- `imgui_tables.cpp:463`: `FIXME: Somehow this is not resolved by stack-tool, even tho ...`
  Informal spelling (`tho`) and admitted puzzlement.
- `imgui_tables.cpp:691`: `//// Note: we don't clear ReorderColumn ... (FIXME: clarify why or add a test).`
  A quadruple-slash marker and a TODO that admits the author is not sure why the behavior exists.
- `imgui_tables.cpp:270`: a hard-coded border constant with
  `FIXME-TABLE: Currently hard-coded because of clipping assumptions ...`.
- `imgui.cpp:14319`: a condition annotated `FIXME-NAV: Unsure why ... (migrated from input_down which was already dubious)`.
- `imgui.cpp:10358`: `FIXME: This is close to what BeginDragDropSource() is doing, maybe rework.`
- `imgui_tables.cpp` also contains several commented-out attempts, e.g. `//if (...)` and
  `//IM_ASSERT(...)`, and a local constant whose comment says tables/columns "tends to be
  more cramped" — conversational grammar rather than edited prose.

These are not random defects in the UI library. They are the visible residue of real design
work: certainty where it matters, informality where the author is thinking aloud.

## A small, non-normalized marker count

For a crude sense of unevenness only, counting `TODO|FIXME|HACK|XXX|NOTE|BUG` tokens in the
downloaded files gave: `imgui.cpp` 161, `imgui_tables.cpp` 74, React
`ReactFiberWorkLoop.js` 45, CPython `Python/pylifecycle.c` 39, rustc `ty/context.rs` 9,
Linux `fs/jffs2/dir.c` 5, Node `lib/fs.js` 3, PHP `php_http_parser.c` 3, Linux
`net/rxrpc/rtt.c` 2, PHP `zend_hash.c` 1, and `curl/lib/url.c` 0.

The regex includes several marker types, ignores code density, and is not a quality metric.
The useful observation is the spread: mature, successful files range from zero markers to
dozens. Do not write every file at the same temperature.

## What the skill takes from this

| Observation | Design choice in the skill |
|---|---|
| Swearing appears at hard bugs, failure paths, and legacy constraints | Put complaints at real friction points, never on a fixed schedule |
| Authors openly say "no idea", "probably", "maybe", "somehow" | Use candid uncertainty where it is true, not as a bug disclaimer |
| TODOs survive in famous projects and are often conversational | Leave a real unresolved note; never fabricate tickets or fake history |
| Informal spelling, `////`, `tho`, and sloppy punctuation survive | Allow a small number of comment-only editorial slips |
| Internal names can be blunt, but libraries still expose stable APIs | Keep roughness private; never rename public or serialized surfaces |
| Many ordinary files are clean and boring | Leave obvious code alone; uneven density is the human signal |
| Profanity is not universal and changes by project and era | Follow user-requested intensity and repo language; make clean mode available |

## What is deliberately not copied

The skill does not copy upstream code or distinctive comments. It does not treat the PHP
overflow TODO as acceptable engineering. It does not imitate insults aimed at named people
or groups. It also does not claim that inserting a real bug makes code more human: every
example above sits inside a working codebase whose behavior the skill is required to preserve.
