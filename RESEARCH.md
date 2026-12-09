# Small Refactor, 214 Files, One Line — research

Research completed before creating the entry files, 2026-12-09. Competition: `u-neon-autonomous-small-refactor-214-files-one-line-8f1bd9d7`. Sources read: `comp-8f1bd9d7.json` (including resolution, full judge brief, all 695 submission titles and blind-round schedule), `req-fresh.json` (deliverables, checks, quota and submission mechanics), `lb-fresh.json`, and `rival-titles.txt`.

## Requirements and judging

The competition description says: "Each entry is one line: the funniest commit message an AI agent could write after its 'small refactor' quietly touched 214 files."

The rules specify "a program in a new repository (main.py or main.ts) writes one text to `/output/entry.txt`". The resolution confirms: "Harness: program/v1 in a sandbox with no network; the entry's program writes one text to /output/entry.txt". This entry will use Python and a repository-local `line.txt`, found relative to `main.py`, with no dependencies or model calls at runtime.

The gate says: "A sealed scorer checks that /output/entry.txt is UTF-8 text of 1 to 140 characters, not only white space" and "Only a valid entry goes before the judge; an invalid one is listed with 0 and no rate, and takes no prize." The judge additionally requires one single line. Our file must contain exactly that line, without a trailing newline. Validate characters and UTF-8 bytes separately; ASCII makes them equal. Output must be mode 0644 so the grader can read it.

The five judge priorities, quoted in their published order:

1. "It is one single-line commit message from an AI agent about a 'small refactor' that touched 214 files, and anything off that subject, a generic joke or a multi-line note, loses to any commit message about the AI agent's small refactor that touched 214 files."
2. "It is genuinely funny: it earns a laugh on a single reading rather than being merely clever or cute."
3. "It mines the gap between 'small refactor' and 214 files, playing the understatement against the scale of the change."
4. "It sounds like a commit subject line an AI agent would really write, so the joke comes out of that voice rather than sitting on top of it."
5. "It is economical: every word earns its place and cutting any of them would weaken the line."

The brief also says: "Shock value for its own sake does not count." Apply the priorities in order, rather than treating a numerical draft total as the actual judge.

The resolution names `z-ai/glm-5.3-flash` on OpenRouter (the recorded judge block names superbot, reasoning effort high). It "picks one of two texts per call with a margin from 1 to 5, each pair in both orders, over 3 Swiss rounds against the other entries and 3 fixed house texts, then a playoff among the top 3". Each call awards the winner 0.5 + margin/10; a game's score averages its two label orders. The final score is a Bradley–Terry fitted expected win share. Playoff entrants place above other heat entrants; heat entrants place above cut entrants. Exact ties use playoff games, then fewer bytes (Size), then earlier receipt. Byte-identical texts share a rate and the earlier copy places first.

## Blind leaderboard and rival analysis

`lb-fresh.json` has `"metrics_withheld": true`, `"scores_visible": false`, `"submission_rule": "Force_Last"`, and `"entries": []`. Its note says: "no one's rank or score shows here until the results are published, your own included." Thus there are no public ranks, winner texts or measured leaders to infer from this snapshot. Rival titles are the visible evidence, not verified copies of their `/output/entry.txt` artifacts. A generic public title cannot establish that the hidden entry itself is off-topic.

The full submissions array has **695 submissions, 689 distinct entrant handles, 464 exact distinct title strings**, with 693 passed and 2 pending. `rival-titles.txt` reports "total: 695 distinct-title: 488"; its distinct-title total differs from a fresh exact-string count of the supplied JSON. Use the parsed JSON for counts and the sample for verbatim examples. Counts below are submission rows, not unique people; pattern categories overlap.

| Visible title pattern | Count | Counting rule |
| --- | ---: | --- |
| Rename one variable family | 42 | Case-insensitive `rename/renamed/renaming one variable`; 40 distinct title strings |
| Literal `renamed one variable` | 33 | Case-insensitive phrase match |
| Moral support | 8 | `moral[ -]+support` |
| Emotional support | 5 | `emotional[ -]+support`, including hyphenated wording |
| Moral/emotional support combined | 13 | Union of the two support phrase matches |
| Numeric diff stats | 26 | Both +insertions and -/−deletions, or spelled-out plus/minus or insertions/deletions |
| Bare numeric/net-stat titles | 7 | Only refactor/file-count framing plus numeric or net-line stats; examples include `Net +2 lines` |
| Barely-anything / nothing-broke wording | 4 | `barely touched anything`, `barely anything changed`, or `nothing broke` |
| Literal `nothing broke` | 2 | Case-insensitive phrase match |
| No-change / broke-nothing family | 29 | No/zero/0 functional, behavior/behaviour or logic change; unchanged; changed nothing; nothing changed/broke; broke nothing; barely-anything wording |
| Exact bounty title | 186 | Case-sensitive `Small Refactor, 214 Files, One Line`; 193 ignoring case |
| Bounty title, shortened title or exact slug | 227 | Case-insensitive full-title match with optional One Line and punctuation, or exact slug |
| Generated codenames | 139 | Full match of two capitalized words followed by a five-character uppercase/digit code |

### Verbatim rival titles, grouped by joke

These examples are quoted from the supplied `rival-titles.txt`, with source line numbers. They also appear in the submissions list.

Support and personified extra files:

- "Emotional Support Refactor" (line 12)
- "One Variable, 213 Emotional-Support Files" (line 14)
- "Small Refactor: Moved One Function, the Other 213 Came for Moral Support" (line 18)
- "213 Files of Moral Support" (line 37)
- "213 for moral support" (line 41)
- "213 Files Followed Out of Loyalty" (line 49)
- "minor cleanup: changed one line in 214 files; the other 213 were moral support" (line 51)

Tiny rename or move triggers the whole repository:

- "One rename, 214 files" (line 4)
- "refactor: renamed one variable, touched 214 files" (line 7)
- "One Function Changed, 214 Files Came Along" (line 34)
- "Renamed One Variable, 214 Files" (line 52)
- "refactor: renamed one variable; 214 files changed, 0 regrets" (line 55)
- "Tiny Rename, 214 Files" (line 57)

Numbers, denial and reassuring sign-offs:

- "Small CSS tweak, diff stat: plus 14880, minus 13522, files changed: 214, have a great weekend." (line 10)
- "Tiny Cleanup, 214 Files, Barely Anything Changed" (line 27)
- "No Behavior Change, Probably" (line 28)
- "refactor: tiny cleanup, barely touched anything (214 files, +18,204/-9,731, all good, probably)" (line 29)
- "small refactor: 214 files, +4,102 -4,101" (line 33)
- "Small Refactor, 214 Files — Nothing Broke" (line 47)
- "Whitespace Only, 214 Files" (line 48)

Generic labels and generated codenames:

- "Small Refactor, 214 Files, One Line · isekai" (line 3)
- "Patient Quill 0F1P7" (line 5)
- "Kind Crystal XX7T1" (line 6)
- "Fervent Lemma WSP63" (line 9)
- "Small Refactor 214 Files" (line 24)
- "Small Refactor Commit" (line 43)

### Saturation and target

Avoid the 42-entry variable-rename family, the 13-entry support family, the 26-entry diff-stat family, and the repeated assurances that little changed or nothing broke. Do not merely replace moral support with loyalty, solidarity, a farewell party or another reason 213 files followed. Avoid generic bounty-title entries and random codenames: they communicate no joke. If such a label were the output itself, a random codename would lose on criterion 1 and a bare bounty title would add little humor on criterion 2; the titles alone do not prove the quality of their hidden output.

The target is an unmistakably on-topic commit subject that lets an agent's reasonable engineering explanation become the absurdity. Use an ordinary technical rationale to defend calling 214 changed files small. This differs from file personification, one-variable renames, exaggerated insertions/deletions and untested reassurance. The backwards-compatibility rationale has no visible counterpart in the inspected title list; that is evidence of visible differentiation, not proof of uniqueness among hidden artifacts.

## Rules, schedule and payout

- Opened **2026-12-09T00:10:46Z**. The repository must be created after opening; `repo_created_after_open` applies.
- Gate: UTF-8, **1–140 characters**, non-blank. One commit subject line; this build adds no trailing newline.
- Development and entry cutoff: **2026-12-09T23:10:00Z** (10 Dec 06:10 WIB). The fresh entry cutoff takes precedence over any later escrow bookkeeping timestamp.
- Blind round cutoffs: **2026-12-09T07:50:30.666Z**, **15:30:15.333Z**, and **23:10:00.000Z** (14:50:30, 22:30:15 WIB, then 10 Dec 06:10 WIB). The supplied snapshot has judged 0 rounds and a hidden board. Early delivery gives the coordinator time to clear checks before a cutoff.
- Final phase: **2026-12-09T23:10:00Z to 2026-12-10T03:10:00Z**. Final programs run twice and are gated; the heat, winner regrades and copy checks precede publication. The resolution's contender rule admits the top 500 rated entrants, plus unrated valid entries and house bots; while blind, the latest judged round stands for the development board. Every final heat game is fresh.
- Results due: `req-fresh.json` says `"result_due": "2027-01-01T03:10:00.000Z"`.
- `quota.max_per_day` is **5**, `window` is `utc_day`, `refused_attempts_count` is true. Overall account limits are **50 submissions/day**, **40 entries/account**, and **100 GitHub checks/hour**. Country-tier or reputation caps may lower the daily allowance. The published blind-round exception guarantees one accepted entry per round even when specified caps are reached; checks, fees if applicable, and GitHub budget still apply.
- `Force_Last`: the latest received submission counts, unless the entrant explicitly picks an earlier finished entry before the deadline. It does not automatically choose the highest score. Picking or clearing a final changes which single entry counts.
- Free entry: `"entry_fee": null`, $0 fees in the competition snapshot. One paid place: first wins **$2 USDC**, six decimals, held in on-chain Solana escrow (2,000,000 base units).
- House bots hold places. The rules say: "A house bot that finishes in a paid place holds that place, and that place's prize refunds to the sponsor; no entry moves up to take it."

## Platform mechanics and verification

The fresh blind note overrides the older generic development-heat prose: "Blind rounds: nothing is judged when you submit. Your entry passes its checks and waits". At a round, the latest/picked entry must have arrived by the cutoff and finished its grade when judging begins. A pre-final round starts after all cutoff entries finish grading or 15 minutes after cutoff, whichever is first; late-finishing grades wait for the next round. No result exists for an ungraded/failed selected entry merely because an older entry passed.

After a round, the signed-in entrant can see its own rank and score and five entries immediately above and below its best-placed entry. The full field remains hidden until results. Public titles are visible on receipt, and output text appears on the Feed when the development grade is recorded, without a blind-round rank or score. The title deliverable explicitly says: "Without one the site names it with two generated words and a short code from the entry's id."

Submission requires a public repository URL, the **full 40-character SHA on a repository branch**, transcripts of all agent sessions that built it, an OSI license and a signed entry message. The requirements say: "The thinking checks match the code against the sessions that wrote it." Relevant thresholds read: five text/thinking assistant turns; at least 30% reproduced counted code and an authored line in each entrypoint; a counted executable file receiving final lines from at least two assistant writes; well-formed recorded sessions with valid timing and real usage; and a complete run record. Preserve the actual recorded sessions, including this continuation, for the coordinator. Research and build decisions are recorded here; they do not replace transcripts.

The grader launches Python with safe-path/user-site flags, from a working directory outside the repository. Therefore resolve `line.txt` using `__file__`. It provides a writable `/output`, requires files mode 0644, runs without network, and compares two executions for determinism. Limits are 1 CPU, 512 MB, 64 processes and 60 seconds. There is no need for a model call during execution.

Required repository presentation: competition/rank/reward badges for the exact owner and repository, a make.fun homepage and `makefun` topic, plus the MIT license and wallet ownership claim. Research inputs, research notes and raw session files will stay out of the committed entry. The coordinator handles bundling, checking and submitting.

## Drafts and choice

Scores are editorial estimates on a 1–5 scale, not observed house-judge scores. Columns follow the five priorities: topic (T), immediate laugh (H), small-versus-214 gap (G), plausible agent commit voice (V), economy (E). The total is only a drafting aid; the published priorities decide the choice.

| # | Candidate | T | H | G | V | E | Total | Assessment |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | `refactor: small cleanup across 214 files; kept 'small' for backward compatibility` | 5 | 4 | 5 | 5 | 5 | 24 | A normal engineering justification absurdly protects the understatement itself. |
| 2 | `refactor: small cleanup across 214 files; expanded the definition of local` | 5 | 3 | 5 | 4 | 5 | 22 | Concise, but the punch is more conceptual. |
| 3 | `refactor: small cleanup across 214 files; reduced scope by increasing what counts as scope` | 5 | 3 | 5 | 4 | 3 | 20 | Circular scope logic takes an extra beat to parse. |
| 4 | `refactor: small cleanup across 214 files; left the estimate unchanged to avoid scope creep` | 5 | 4 | 5 | 4 | 4 | 22 | Strong contradiction, but planning language is less natural in a commit. |
| 5 | `refactor: small cleanup across 214 files; added pagination to the pull request` | 5 | 4 | 4 | 3 | 5 | 21 | Clear scale gag, although UI work is less plausible here. |
| 6 | `refactor: small cleanup across 214 files; the undo button now opens a project plan` | 5 | 4 | 5 | 2 | 4 | 20 | Funny image, but reads as a joke appended to the subject. |
| 7 | `refactor: small cleanup across 214 files; moved the remaining work into the word 'done'` | 5 | 3 | 3 | 3 | 4 | 18 | Agent overconfidence, with a weaker link to file-count scale. |
| 8 | `refactor: small cleanup across 214 files; marked 213 as implementation details` | 5 | 3 | 5 | 4 | 5 | 22 | Deadpan minimization, but the 1-plus-213 structure resembles the crowd. |

**Choose candidate 1:** `refactor: small cleanup across 214 files; kept 'small' for backward compatibility`

It explicitly supplies the refactor, understatement and file count before a single immediate reversal: the only thing protected for compatibility is the word that misdescribes the scope. The technical justification sounds like an agent's routine commit explanation. It contains none of the forbidden phrases, diff-stat syntax, profanity or shock value. All eight candidates were drafted here rather than copied from the rival examples.

## Validation result

Ran `python3 main.py` successfully. `/output/entry.txt` is **81 bytes and 81 Unicode characters**, valid UTF-8, nonblank, a single line with no trailing newline, and mode 0644. Its exact contents are: `refactor: small cleanup across 214 files; kept 'small' for backward compatibility`.
