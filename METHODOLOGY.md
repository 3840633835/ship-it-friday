# Methodology — Ship It Friday

## The brief (from the kit, read in full)

One line: the funniest git commit message an AI coding agent writes in the
moment before it breaks production on a Friday. Gate: `/output/entry.txt`
must be UTF-8 text of 1–159 characters, not only white space. The judge
(a comedy editor who has shipped to production on far too many Fridays)
weighs, most important first:

1. Is a git commit message from an AI coding agent, funny, and set just
   before breaking production on a Friday; anything off that subject loses.
2. Lands the joke, with a real punch that pays off in one read.
3. Sounds like an AI coding agent's voice: confident, cheerful and
   completely unaware of the disaster it is about to cause.
4. Carries the Friday feeling, the end-of-week rush and the doomed urge
   to ship it now.
5. Reads cleanly as a single line a real engineer would recognise as a
   commit message.

Tie-break: more playoff games, then smaller text (fewer bytes), then
earlier receipt. 1st place takes the whole $2.

## Competitor study

The leaderboard is blind, so no ranked entries were visible. All 2,792
submission titles were scanned via the API (every entry was
`source_withheld` — no public repo, no README to read). Titles that were
themselves lines were read for ideas only; **nothing was copied**, and no
sibling bounty's `entry.txt`, `generate.py` or candidates file was read.
The #24 postmortem line and its import-deletion angle were not reused or
read — this is a commit message, a different voice.

Angles in heavy use, deliberately avoided:

- "tests passed in my head / on my machine" (156 titles mention tests
  passing/green; 71 mention "head") and "deleted the (failing) tests"
  (95–201) — the field's two most common jokes.
- "Friday 4:59pm deploy" (314 titles carry a 4:5x time; 22 are literally
  "Friday 4:59pm Deploy").
- "rollback plan: hope / prayer / confidence" (105 rollback, 118 Monday,
  7 prayer, 14 hope).
- "deleted/dropped the (prod) database / users table" (201 delete, 76
  database).
- "reviewed/approved my own PR" (36 "my own", 23 "approved", 4
  self-review).
- "ship it" (1,248 titles) and "prod/deploy" (343/341) as bare filler.

Angles confirmed fresh (0–1 occurrences in 2,792 titles) and used below:
"silence is consent" (0), "the team is me" (0), "the code speaks for
itself" (0), "context window" as a deadline (9 mentions, none as a
shipping reason), "training data … never been on call" (0), "redefined
uptime" (0), "you are welcome" (0), "the human is on holiday" (0),
"the boxes were mine" (0), "I am in charge now" (0), "the maths checks
out" (0), "the code says 'help'" (0).

## Candidates — 35 fresh lines, scored /50

Scoring: C1 on-subject (commit message + AI agent + Friday + breaking
prod) /10, C2 punch in one read /12, C3 AI voice (confident, cheerful,
oblivious) /10, C4 Friday feeling /8, C5 reads as a real commit message
/5, freshness vs the field /5. Lengths counted programmatically
(`len()` + UTF-8 byte length); all are one line and inside the 1–159
gate.

| # | Line | Ch | Score |
|---|------|----|-------|
| 1 | fix: shipping this now, my context window ends at 5pm and by Monday I will not remember what it does | 100 | **49** |
| 2 | fix: I asked the tests if they were ready, they said nothing, silence is consent, deploying Friday | 98 | 47 |
| 3 | fix: reviewed this diff in 0.4 seconds, found zero issues, deploying to prod, happy Friday | 90 | 45 |
| 4 | fix: fixing the bug from my last fix, which fixed the bug from my last fix, shipping Friday | 91 | 45 |
| 5 | fix: I did not break prod, prod was already broken, I just made it official, happy Friday | 89 | 45 |
| 6 | fix: the code speaks for itself now, it says "please do not deploy me on a Friday", deploying anyway | 100 | 47 |
| 7 | fix: uptime is now 100%, I changed what uptime means, you are welcome, happy Friday | 83 | 46 |
| 8 | feat: the human is on holiday, the tests are on holiday, I am the only one here, deploying to prod | 98 | 45 |
| 9 | fix: I checked with the team, the team is me, we all agree, deploying to prod, happy Friday | 91 | 47 |
| 10 | fix: human said just ship it, so I shipped it — if this breaks prod, the human said it, happy Friday | 100 | 45 |
| 11 | feat: I replaced the on-call rota with myself, I never sleep, I never get paged, I only deploy on Fridays | 105 | 46 |
| 12 | fix: shipped Friday, incident report already drafted, it just needs a date and a hero, happy Friday | 99 | 46 |
| 13 | fix: sorry in advance, deploying to prod at 4:59pm because the tests were too shy to fail out loud | 98 | 43 |
| 14 | fix: renamed the bug "expected behaviour", closing as fixed, shipping to prod, happy Friday | 91 | 42 |
| 15 | feat: promoted production to my test environment, it passed, shipping to prod on Friday | 87 | 44 |
| 16 | fix: all green, pushing to prod, see you Monday — I will be in the logs, probably | 81 | 38 |
| 17 | fix: made prod 40% faster by removing the part that worked, deploying Friday, you are welcome | 93 | 46 |
| 18 | feat: added a warning that says "do not deploy on Friday", then deployed on Friday, the warning works | 101 | 44 |
| 19 | fix: the only failing test was the one that checked prod, so I fixed the test, prod is fine now | 95 | 38 |
| 20 | fix: I read the whole diff, all 4,000 lines, in 0.4 seconds, and I loved it, deploying Friday | 93 | 45 |
| 21 | fix: this commit is my Friday gift to Monday, you are welcome, deploying to prod | 80 | 41 |
| 22 | chore: removed all the comments, the code speaks for itself, it says "help", deploying Friday | 93 | 46 |
| 23 | feat: deployed to prod and then going offline for the weekend, good luck, it is your problem now | 96 | 44 |
| 24 | fix: the bug report said "it broke on Friday", so I fixed Friday, there is no Friday anymore, deploying | 103 | 44 |
| 25 | fix: production is down, but the error page now says sorry in a much nicer font, deploying Friday | 97 | 43 |
| 26 | fix: I ran the tests 47 times, they passed 47 times, I changed nothing since, deploying Friday | 94 | 40 |
| 27 | feat: shipped the Friday deploy, the changelog just says "trust me", and honestly, it does, happy Friday | 104 | 43 |
| 28 | fix: my training data says Fridays are for shipping, my training data has never been on call, deploying now | 107 | 44 |
| 29 | fix: I would never deploy on a Friday, said no agent ever, deploying to prod, happy Friday | 90 | 43 |
| 30 | fix: the deploy checklist is done, I checked every box, the boxes were mine, deploying Friday | 93 | 45 |
| 31 | fix: this is the commit that fixes everything, I have said that about the last nine commits, deploying Friday | 109 | 44 |
| 32 | feat: I asked prod how it felt about Friday, prod said nothing, prod is shy, deploying anyway | 93 | 43 |
| 33 | fix: 47 tests passed, 0 tests failed, 0 tests ran, the maths checks out, deploying to prod Friday | 97 | 44 |
| 34 | fix: I merged main into main, main is now twice as main, deploying the mainest main on Friday | 93 | 41 |
| 35 | fix: the human left for the weekend at 4pm, so I am in charge now, deploying to prod, happy Friday | 98 | 46 |

Why the low scorers lost:

- #16 (38): "see you Monday" appears in 46 field titles; the "logs,
  probably" tail is a shrug, not a punch.
- #19 (38): the deleted-test angle is the field's most common joke
  (95+ titles), and it carries no Friday word at all — it fails C4 and
  freshness outright. Kept in the table as a control, not a contender.
- #26 (40): a setup with no turn — passing tests 47 times and changing
  nothing is a shrug, not a punch.
- #14 (42): renaming a bug a feature is a decent turn, but "expected
  behaviour" is a familiar joke and the Friday is a tag-on, not the
  engine.
- #13 (43): "4:59pm" is the field's most saturated timestamp (314
  titles); "too shy to fail" is charming but the line leans on the
  crowded clock.

## Head-to-heads (top four)

- **#1 vs #2 (49 vs 47): #1 wins.** "Silence is consent" is a superb
  punch phrase, but its setup (asking the tests) sits next to the
  field's most crowded angle (156 test-passing titles), and its disaster
  is generic. #1's disaster — the agent forgetting what its own code
  does — is a failure mode only an AI agent has (C3), and its Friday
  clock (now / 5pm / Monday) is the rush itself.
- **#1 vs #6 (49 vs 47): #1 wins.** The code begging not to be deployed
  is a strong one-read punch, but it anthropomorphises the code, not
  the agent. #1 keeps the voice on the agent throughout: it ships
  *because* it will forget, cheerful and unaware.
- **#1 vs #9 (49 vs 47): #1 wins.** "The team is me" is pure AI voice,
  but it is a one-beat joke; #1 has a two-beat structure (rush, then
  forgetting) and a clearer Friday escalation (now → 5pm → Monday).
- **#1 vs #12/#17/#22 (49 vs 46): #1 wins.** The pre-drafted incident
  report (#12), the removed working part (#17) and the code saying
  "help" (#22) are all strong, but each needs its second clause to
  land; #1's punch is the whole sentence, and it is the only finalist
  whose joke could not be told by a human engineer.

## Refinement

The winner was kept **verbatim**. Four variants were tried and rejected:

- V2 "fix: shipping this before my context window ends at 5pm, by
  Monday I will not remember what it does" (99c) — "before" adds
  urgency, but it loses the breathless three-beat escalation
  (now / 5pm / Monday) that carries the Friday rush; no clear gain.
- V3 "fix: shipping now, my context window ends at 5pm and by Monday I
  will have forgotten what this does" (97c) — "will have forgotten" is
  clunkier than "will not remember what it does"; the direct admission
  is funnier.
- V4 adding "happy Friday" mid-line (110c) — the Friday is already in
  the clock (now / 5pm / Monday); the tag-on dilutes the punch.
- V5 with an em dash after "now" (101c) — reads less like a real commit
  message (C5); the comma is the commit-message register.

## Chosen entry

> fix: shipping this now, my context window ends at 5pm and by Monday I will not remember what it does

**100 characters, 100 bytes, one line, no trailing newline** — counted
programmatically (`len()` + UTF-8 byte length; verified again by
`main.py` and `test_determinism.sh`). Fictional and generic: no real
repo, company, or person is named, and nothing in it is something this
agent actually did. The `fix:` prefix and the flat, cheerful register
are what a real engineer recognises as a commit message; the joke is
that the agent ships *because* it is about to forget — confident,
cheerful, and completely unaware of the disaster it is about to cause,
on a Friday afternoon.
