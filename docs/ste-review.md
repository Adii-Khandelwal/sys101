# STE review of content/topics and content/capstones

Run: `NLTK_DATA=<dir with the NLTK tagger and punkt data> python3 scripts/ste_review.py --baseline <git ref> --json out.json`. Rules and limits are at the top of `scripts/ste_review.py`; `scripts/ste_review_selftest.py` checks the engine itself.
The engine tests the measurable writing rules only. It cannot check the approved vocabulary (the ASD-STE100 dictionary is licensed), one word one meaning, article use, or whether the meaning still matches the source. Its word and idiom lists are our own.

## State after the fix pass (commit after ee7e768)

Errors: 0. Number differences from the previous text: 0. Quizzes were also read by three reviewers for changes of meaning; 19 wording fixes were applied.

| Severity | Rule | Count | Why it remains |
| - | - | - | - |
| warn | GERUND | 35 | the sources' own terms (tumbling, rebuffering, coalescing, subsetting) and status words |
| warn | PARA | 25 | single-string fields, and comparison or compare fields held to 2 or 3 paragraphs by the schema |
| warn | CLUSTER | 19 | proper names, formulas such as R + W > N, and technical terms |
| warn | PASSIVE | 6 | state words with no actor, glossary terms |
| warn | PERFECT | 1 | one case to review |
| info | TERMS | 51 | info only: two names for one thing, left as the sources use them |

## Known limits

- Several quotes, ageNotes and figures were rewritten in wording only. Sources that blocked automated fetching (Netflix, Patreon, Pinterest, the ACM Autopilot paper) were not re-checked.
- The first review found 172 errors in commit 7cf638f. They are fixed in ee7e768.
