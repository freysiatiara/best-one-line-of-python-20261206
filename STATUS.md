# STATUS — Best One Line of Python (u-mfnakmal-best-one-line-of-python-04eb5875)

## Winner

```
print((lambda g:g(g,[1,[2,[3,4],5],6]))(lambda s,x:[y for i in x for y in(s(s,i)if isinstance(i,list)else[i])]))
```

- 112 chars (113 with the trailing newline in entry.txt), inside the 1–500 gate.
- Real execution output: `[1, 2, 3, 4, 5, 6]`
- Mechanism: anonymous recursive lambda flattens arbitrarily nested lists
  by passing itself to itself — no name, no loop, no import. Every Python
  developer has needed to flatten a nested list; the self-application trick
  is the surprise, the flattening is the real job.
- Distinct from the field so far (Mandelbrot, Eight Queens, non-mutating
  deep merge): none of those mechanisms is used here.

## Candidates — all 15 executed with python3 before selection

| # | Idea | Chars | Runs | Output |
|---|------|-------|------|--------|
| C01 | Recursive-lambda flatten | 96 | yes | `[1, 2, 3, 4, 5, 6]` |
| C02 | Safe deep-get via reduce | 123 | yes | `42` |
| C03 | XOR finds the unpaired element | 65 | yes | `5` |
| C04 | Missing number via Gauss sum | 52 | yes | `3` |
| C05 | Function composition | 66 | yes | `18` |
| C06 | Binet closed-form Fibonacci | 56 | yes | `[0, 1, 1, 2, 3, 5, 8, 13, 21, 34]` |
| C07 | Run-length encode via groupby | 77 | yes | `[('a', 3), ('b', 2), ('c', 1)]` |
| C08 | One-line quicksort | 120 | yes | `[1, 2, 3, 5, 7, 9]` |
| C09 | Chunk a list into triples | 64 | yes | `[[1, 2, 3], [4, 5, 6], [7]]` |
| C10 | Y-combinator factorial | 123 | yes | `720` |
| C11 | Collatz sequence via walrus | 69 | yes | `[27, 82, 41, 124, 62, 31, 94, 47, 142, 71, 214, 107, 322, 161, 484]` |
| C12 | Group anagrams | 137 | yes | `{'abt': ['bat'], 'aet': ['eat', 'tea', 'ate'], 'ant': ['tan', 'nat']}` |
| C13 | Power set via combinations | 82 | yes | `[(), ('a',), ('b',), ('c',), ('a', 'b'), ('a', 'c'), ('b', 'c'), ('a', 'b', 'c')]` |
| C14 | ROT13 via str.translate | 158 | yes | `Hello, World!` |
| C15 | Extract URLs via regex | 113 | yes | `['https://example.com/a', 'http://x.org/b']` |

C09 first failed (walrus in a comprehension: `len(l)` in `range()` is
evaluated before the walrus binds `l`) and was fixed with a lambda
wrapper before selection. All other candidates ran first try.

## Pairwise bracket — king-of-the-hill, judge's 5 criteria in order

No numeric scores were used. Each pairing was decided on the judge's
criteria: (1) surprising AND useful, (2) surprise on first read — a real
idea, not a stunt, (3) useful/clever, (4) runs as written, (5) tight and
legible. Champion starts as C01; each challenger faces the champion.

| Round | Pairing | Winner | Reason (one line) |
|-------|---------|--------|-------------------|
| 1 | C01 vs C02 | C01 | Deep-get is elegant, but flatten's self-recursing lambda is the bigger aha on a problem every dev hits. |
| 2 | C01 vs C03 | C01 | XOR odd-one-out is a neat trick but a narrow job; flatten is a general tool. |
| 3 | C01 vs C04 | C01 | Missing-number is an interview trick; flatten is a utility you actually reuse. |
| 4 | C01 vs C05 | C01 | Compose is an elegant FP idea but abstract; flatten does a concrete job. |
| 5 | C01 vs C06 | C01 | Binet's closed form is beautiful but a curiosity; flatten is a tool. |
| 6 | C01 vs C07 | C01 | RLE via groupby is a real compression job, but flatten's recursive-lambda insight surprises more. |
| 7 | C01 vs C08 | C01 | Quicksort-in-a-lambda is the best-known Python one-liner there is; flatten is less hackneyed. |
| 8 | C01 vs C09 | C01 | Chunking by slicing is the obvious approach; flatten's trick is more surprising. |
| 9 | C01 vs C10 | C01 | Y-combinator is the most surprising read, but it is a stunt; criterion 1 demands surprising AND useful. |
| 10 | C01 vs C11 | C01 | Collatz is a curiosity demo; flatten is a working utility. |
| 11 | C01 vs C12 | C01 | Anagram grouping is genuinely useful, but flatten's mechanism is more surprising and more universal. |
| 12 | C01 vs C13 | C01 | Power set via combinations is the obvious itertools approach; flatten surprises more. |
| 13 | C01 vs C14 | C01 | ROT13 is a classic but well-known; flatten wins on surprise. |
| 14 | C01 vs C15 | C01 | Regex URL extraction is practical but the obvious approach; flatten wins. |

Absolute winner: **C01 — recursive-lambda flatten**.

## Final tightening of the winner

The submitted text is C01's mechanism in anonymous self-application
form — the lambda passes itself to itself instead of being bound to a
name with a semicolon (`f=lambda...;print(f(...))`). Same mechanism,
same output, no assignment, no statement separator, a pure expression.
Verified separately: runs cleanly, prints `[1, 2, 3, 4, 5, 6]`, 112 chars.

## Verification (grader-style, local)

- Repo copied read-only to a temp dir, `python3 main.py` run from a
  foreign cwd: `/output/entry.txt` byte-identical across two runs,
  mode 0644.
- Entry text is 113 bytes incl. trailing newline, UTF-8, not whitespace-only.
- The one-liner itself executed standalone with python3 and prints
  `[1, 2, 3, 4, 5, 6]`.
- Stdlib only in main.py; output written with plain open()/write() +
  os.chmod(path, 0o644); no tempfile.mkstemp.
