# STE review of content/topics and content/capstones

Run with `NLTK_DATA=<dir> python3 scripts/ste_review.py --baseline <ref> --json out.json` (rules and limits: top of `scripts/ste_review.py`; self-check: `scripts/ste_review_selftest.py`).
Reviewed commit: 7cf638f against its parent. The engine tests the measurable writing rules only. It cannot check the approved vocabulary (the ASD-STE100 dictionary is licensed), one word one meaning, article use, or whether the meaning still matches the source.

## Totals

| Severity | Rule | Count |
| - | - | - |
| error | WORD | 95 |
| error | LEN | 76 |
| error | PUNCT | 1 |
| warn | GERUND | 500 |
| warn | PARA | 303 |
| warn | MODAL | 264 |
| warn | PERFECT | 207 |
| warn | PASSIVE | 206 |
| warn | CLUSTER | 88 |
| warn | FIGURE | 64 |
| warn | PROGRESS | 20 |
| warn | NUMDRIFT | 5 |
| info | TERMS | 52 |

## Number check against the previous text

5 differences, all explained: 2024 in `live-video` (the corrected Live Origin label), 2022 in `caching` (a post id, not text), 50 and 16 in `storage-engines` (both on the MyRocks paper: space reduction was about 50 percent, the default block was 16 KB), 18 in `transactions-and-mvcc` (the unverified PostgreSQL 18 note, removed on purpose).

## Errors by file

| File | LEN | WORD | PUNCT |
| - | - | - | - |
| topics/probabilistic-data-structures.json | 4 | 13 | 0 |
| topics/cap.json | 4 | 8 | 0 |
| topics/time-clocks-and-consistency.json | 8 | 4 | 0 |
| topics/safe-deployments.json | 4 | 6 | 0 |
| topics/observability-and-slos.json | 7 | 2 | 0 |
| topics/rate-limiting.json | 2 | 7 | 0 |
| topics/circuit-breakers.json | 2 | 5 | 0 |
| topics/idempotency-and-retries.json | 1 | 6 | 0 |
| capstones/chat-messaging.json | 1 | 5 | 0 |
| topics/log-based-streaming.json | 3 | 3 | 0 |
| topics/stream-vs-batch-processing.json | 2 | 4 | 0 |
| topics/consensus.json | 3 | 2 | 0 |
| topics/disaster-recovery-and-backups.json | 0 | 5 | 0 |
| topics/event-driven-architecture.json | 5 | 0 | 0 |
| topics/failover.json | 2 | 3 | 0 |
| topics/api-design-rpc-rest-graphql.json | 2 | 2 | 0 |
| topics/autoscaling-and-capacity.json | 4 | 0 | 0 |
| topics/consistent-hashing.json | 1 | 3 | 0 |
| topics/object-storage.json | 3 | 1 | 0 |
| topics/overload-and-cascading-failures.json | 2 | 1 | 1 |
| topics/sharding.json | 2 | 2 | 0 |
| capstones/notifications.json | 2 | 1 | 0 |
| topics/databases.json | 3 | 0 | 0 |
| topics/indexing.json | 2 | 1 | 0 |
| capstones/metrics-pipeline.json | 0 | 2 | 0 |
| capstones/social-graph-store.json | 0 | 2 | 0 |
| topics/cdns.json | 0 | 2 | 0 |
| topics/distributed-transactions.json | 1 | 1 | 0 |
| topics/dns.json | 1 | 1 | 0 |
| topics/http-tcp-tls.json | 1 | 1 | 0 |
| topics/real-time-delivery.json | 1 | 1 | 0 |
| capstones/file-sync.json | 1 | 0 | 0 |
| topics/caching.json | 0 | 1 | 0 |
| topics/message-queues.json | 1 | 0 | 0 |
| topics/traffic-steering-and-draining.json | 1 | 0 | 0 |

## Error list

| File | Key | Finding | Text |
| - | - | - | - |
| capstones/chat-messaging.json | `brief.text` | LEN: 29 words (max 25) | Design five parts: the connection layer, the store of recent messages, the push path to th |
| capstones/chat-messaging.json | `decisions[0].realChoice.text` | WORD: 'typically' -> usually | This is typically the only HTTPS pull that it makes. |
| capstones/chat-messaging.json | `decisions[0].realChoice.text` | WORD: 'roughly' -> about | It also says less network congestion led to roughly 20% fewer people who see errors when t |
| capstones/chat-messaging.json | `decisions[1].realChoice.text` | WORD: 'roughly' -> about | The change to Thrift cut the payload size on the wire by roughly 50%. |
| capstones/chat-messaging.json | `decisions[8].realChoice.text` | WORD: 'roughly' -> about | The platform scales horizontally for roughly 500 million members. |
| capstones/chat-messaging.json | `compare` | WORD: 'roughly' -> about | The Messenger gains are in data use (about 40%) and send errors (roughly 20%), not in deli |
| capstones/file-sync.json | `decisions[0].realChoice.text` | LEN: 27 words (max 25) | The checklist also asked about earlier refactoring and hotspot work, about knowledge of th |
| capstones/metrics-pipeline.json | `quiz[3].options[0]` | WORD: 'requires' -> needs | It samples less often than the 15-second granularity that it requires |
| capstones/metrics-pipeline.json | `quiz[3].wrong[0]` | WORD: 'requirement' -> need | The 15-second granularity is a stated requirement. |
| capstones/notifications.json | `summary` | LEN: 27 words (max 25) | The page uses five posts from four companies: Patreon 2026 (fanout), Pinterest 2020 (volum |
| capstones/notifications.json | `decisions[1].realChoice.text` | WORD: 'requirement' -> need | The post lists this as a requirement and gives no measured result for it. |
| capstones/notifications.json | `diagram.failures[3].label` | LEN: 28 words (max 25) | The system traces a notification flow in the trace of the sender at full fidelity (the pos |
| capstones/social-graph-store.json | `decisions[2].realChoice.text` | WORD: 'typically' -> usually | The team chose a few regions that are close enough that latency inside one region is typic |
| capstones/social-graph-store.json | `quiz[1].question` | WORD: 'just' -> (cut or only) | It reads an edge that a client just wrote. |
| topics/api-design-rpc-rest-graphql.json | `summary.figures[0].label` | WORD: 'utilization' -> use | up to 60% reduction in latency and 8% improvement in resource utilization |
| topics/api-design-rpc-rest-graphql.json | `lesson.workedExample.steps[0].explanation` | LEN: 22 words (max 20) | A client asks for the first five products with a few plain fields of each, such as a title |
| topics/api-design-rpc-rest-graphql.json | `posts[1].digest.constraints` | WORD: 'really' -> (cut) | It had to show the load that a request really causes. |
| topics/api-design-rpc-rest-graphql.json | `posts[1].digest.walkthrough[3].explanation` | LEN: 23 words (max 20) | If the query returns fewer records than it asked for, the server refunds the difference be |
| topics/autoscaling-and-capacity.json | `posts[0].digest.walkthrough[0].explanation` | LEN: 22 words (max 20) | For memory it keeps only the peak of each window, because too little memory hurts a task m |
| topics/autoscaling-and-capacity.json | `posts[0].digest.walkthrough[1].explanation` | LEN: 21 words (max 20) | The recommender then adds a safety margin of 10 to 15 percent and takes the highest value  |
| topics/autoscaling-and-capacity.json | `posts[1].digest.walkthrough[1].explanation` | LEN: 21 words (max 20) | The forecasters predict metrics that scaling does not change, such as queries per second,  |
| topics/autoscaling-and-capacity.json | `posts[1].digest.walkthrough[3].explanation` | LEN: 21 words (max 20) | If there is no usable cycle, a second model looks at only the last hour or two and extends |
| topics/caching.json | `posts[1].digest.walkthrough[5].explanation` | WORD: 'just' -> (cut or only) | This way a service reads back what it just wrote. |
| topics/cap.json | `thirtySeconds` | LEN: 30 words (max 25) | In a quorum store with N replicas, a write needs W acknowledgements and a read needs R. If |
| topics/cap.json | `lesson.mentalModel.body` | WORD: 'sufficient' -> enough | This overlap is necessary but not sufficient for strong consistency. |
| topics/cap.json | `lesson.howItWorks.steps[2].explanation` | WORD: 'sufficient' -> enough | This is necessary but not sufficient for strong consistency, because concurrent writes sti |
| topics/cap.json | `lesson.howItWorks.steps[3].explanation` | LEN: 21 words (max 20) | Lower R and W, so that R plus W is at most N. Then reads and writes succeed with fewer rep |
| topics/cap.json | `lesson.workedExample.steps[0].explanation` | WORD: 'sufficient' -> enough | This overlap is necessary but not sufficient for strong consistency. |
| topics/cap.json | `lesson.quiz[2].options[2]` | WORD: 'sufficient' -> enough | Reads that overlap the latest acknowledged write, which is necessary but not sufficient fo |
| topics/cap.json | `lesson.quiz[2].why` | WORD: 'sufficient' -> enough | This is necessary but not sufficient for strong consistency. |
| topics/cap.json | `lesson.quiz[2].wrong[0]` | WORD: 'sufficient' -> enough | R + W > N is necessary but not sufficient. |
| topics/cap.json | `lesson.exercises[0].tradeoffs` | WORD: 'just' -> (cut or only) | R = 1 can return a slightly stale entry just after an update. |
| topics/cap.json | `posts[0].digest.tradeoffs.why` | LEN: 26 words (max 25) | For the shopping cart and similar services, a refused write during a partition is worse th |
| topics/cap.json | `posts[1].digest.failures` | LEN: 27 words (max 25) | This is our reading and not a statement in the paper: a partitioned minority of replicas c |
| topics/cap.json | `glossary[4].definition` | WORD: 'sufficient' -> enough | This is necessary but not sufficient for strong consistency. |
| topics/cdns.json | `posts[1].digest.walkthrough[5].explanation` | WORD: 'roughly' -> about | In a cluster, a file is on a number of servers roughly in proportion to its popularity. |
| topics/cdns.json | `lesson.quiz[3].why` | WORD: 'just' -> (cut or only) | Smaller pools mean that fewer requests find an open connection, just when traffic grows. |
| topics/circuit-breakers.json | `lesson.workedExample.steps[0].explanation` | WORD: 'roughly' -> about | At Zalando, the breaker of a client stayed open for hours and blocked roughly 95% of its r |
| topics/circuit-breakers.json | `posts[0].digest.problem` | WORD: 'roughly' -> about | At Zalando, the circuit breaker of a client stayed open for hours and blocked roughly 95%  |
| topics/circuit-breakers.json | `posts[0].digest.walkthrough[1].explanation` | WORD: 'roughly' -> about | The breaker stays open for hours and blocks roughly 95% of requests. |
| topics/circuit-breakers.json | `posts[0].digest.walkthrough[6].explanation` | LEN: 22 words (max 20) | CPU averaged over minutes shows only a small blip, so the autoscaler does not react and th |
| topics/circuit-breakers.json | `posts[1].digest.walkthrough[1].explanation` | LEN: 21 words (max 20) | A hash with timing information changes which users the service sheds, so it does not alway |
| topics/circuit-breakers.json | `posts[1].digest.walkthrough[5].explanation` | WORD: 'typically' -> usually | Requests that wait too long time out of the queue, typically at 33% of the normal request  |
| topics/circuit-breakers.json | `comparison` | WORD: 'roughly' -> about | A breaker stayed open for hours and blocked roughly 95% of requests. |
| topics/consensus.json | `lesson.workedExample.steps[3].explanation` | LEN: 24 words (max 20) | The log of B includes "set x = 5" and is at least as current as the log of C, so C votes f |
| topics/consensus.json | `lesson.quiz[3].question` | WORD: 'just' -> (cut or only) | In a three-node cluster, the leader crashes just after committing an entry on itself and o |
| topics/consensus.json | `lesson.quiz[3].options[2]` | WORD: 'really' -> (cut) | Entries are never really lost, because every client keeps a cached copy and resends it if  |
| topics/consensus.json | `posts[0].digest.walkthrough[2].explanation` | LEN: 22 words (max 20) | The guide gives a typical round trip of about 50 ms in the United States and up to 400 ms  |
| topics/consensus.json | `posts[1].digest.walkthrough[4].explanation` | LEN: 23 words (max 20) | It says that Leader Fortification stops a leader from an unexpected loss of leadership, so |
| topics/consistent-hashing.json | `posts[0].digest.walkthrough[1].explanation` | LEN: 21 words (max 20) | Rust alignment rules keep a normal struct at 8 bytes, so the team saved each entry as a ra |
| topics/consistent-hashing.json | `lesson.howItWorks.steps[2].explanation` | WORD: 'just' -> (cut or only) | The new points take the keys just before them. |
| topics/consistent-hashing.json | `lesson.howItWorks.stepper.frames[2].caption` | WORD: 'just' -> (cut or only) | D takes the keys just before its point, so k2 moves from B to D. |
| topics/consistent-hashing.json | `lesson.howItWorks.stepper.frames[3].caption` | WORD: 'just' -> (cut or only) | Only the keys just before the point of D moved. |
| topics/databases.json | `posts[0].digest.walkthrough[1].explanation` | LEN: 21 words (max 20) | Every index then needs a new entry that points to it, also an index on a column that did n |
| topics/databases.json | `posts[1].digest.walkthrough[0].explanation` | LEN: 21 words (max 20) | The team standardised the character set, the collation and the client settings, so that da |
| topics/databases.json | `lesson.workedExample.steps[0].explanation` | LEN: 23 words (max 20) | A post from 2016 about Postgres 9.2 shows that an update to one row wrote a new row versio |
| topics/disaster-recovery-and-backups.json | `summary.figures[1].label` | WORD: 'roughly' -> about | lost roughly 5,000 projects, 5,000 comments and 700 new user accounts |
| topics/disaster-recovery-and-backups.json | `lesson.howItWorks.steps[1].explanation` | WORD: 'just' -> (cut or only) | You can stop just before the mistake. |
| topics/disaster-recovery-and-backups.json | `lesson.workedExample.steps[3].explanation` | WORD: 'roughly' -> about | This was roughly 5,000 projects, 5,000 comments and 700 new user accounts. |
| topics/disaster-recovery-and-backups.json | `lesson.exercises[1].answer` | WORD: 'just' -> (cut or only) | Then you can restore to any moment and stop just before the bad change. |
| topics/disaster-recovery-and-backups.json | `glossary[3].definition` | WORD: 'just' -> (cut or only) | A restore of a base backup, and a replay of the change log up to a chosen moment, such as  |
| topics/distributed-transactions.json | `lesson.quiz[5].options[1]` | WORD: 'simply' -> (cut) | Consensus removes the need for a commit decision, because replicas simply vote on every wr |
| topics/distributed-transactions.json | `posts[1].digest.takeaways` | LEN: 26 words (max 25) | If the rounds overlap and the system confirms them once at commit, the cost changes from O |
| topics/dns.json | `posts[0].digest.walkthrough[4].step` | WORD: 'just' -> (cut or only) | Write just that record |
| topics/dns.json | `lesson.workedExample.steps[6].explanation` | LEN: 23 words (max 20) | The time until everyone sees a change is the time of the pipeline plus the longest TTL on  |
| topics/event-driven-architecture.json | `lesson.howItWorks.steps[1].explanation` | LEN: 28 words (max 20) | If it writes to the database and to the broker (the server that holds the log) in two step |
| topics/event-driven-architecture.json | `lesson.howItWorks.steps[4].explanation` | LEN: 27 words (max 20) | Examples are a materialised view (a precomputed table that stays up to date), a search ind |
| topics/event-driven-architecture.json | `lesson.exercisesOutcome` | LEN: 30 words (max 25) | After this you can use events in a coupled flow, design a platform for many event pipeline |
| topics/event-driven-architecture.json | `posts[0].digest.walkthrough[2].explanation` | LEN: 29 words (max 20) | The framework has filtering and mapping, windowed aggregation (sum, average, max, min), wi |
| topics/event-driven-architecture.json | `posts[1].digest.failures` | LEN: 29 words (max 25) | The team fixed this with WAL mode, then with 50 shard files, then with a mutex for each sh |
| topics/failover.json | `lesson.mentalModel.body` | LEN: 26 words (max 25) | Some clients use DNS (the lookup that turns a name into an address) with a time to live (h |
| topics/failover.json | `lesson.exercises[0].answer` | WORD: 'require' -> need | Before you declare a failure, require agreement from many vantage points. |
| topics/failover.json | `lesson.exercises[2].answer` | WORD: 'just' -> (cut or only) | Do not launch one just in time. |
| topics/failover.json | `posts[1].digest.walkthrough[3].explanation` | WORD: 'just' -> (cut or only) | They do not launch a replacement just in time. |
| topics/failover.json | `posts[1].digest.failures` | LEN: 26 words (max 25) | It names one failure mode that it designs around: gray failures, such as software bugs tha |
| topics/http-tcp-tls.json | `posts[0].digest.takeaways` | WORD: 'really' -> (cut) | Roll out in stages against live metrics to learn what a change really does. |
| topics/http-tcp-tls.json | `posts[2].digest.walkthrough[0].explanation` | LEN: 24 words (max 20) | A first HTTPS visit needs a DNS lookup, then one round trip for TCP, two for TLS 1.2 and o |
| topics/idempotency-and-retries.json | `thirtySeconds` | LEN: 29 words (max 25) | Retries at every layer multiply the load: the 2019 Builders' Library post of Amazon Web Se |
| topics/idempotency-and-retries.json | `posts[1].digest.walkthrough[4].explanation` | WORD: 'just' -> (cut or only) | With only the budget for each request, request volume then goes to just below three times  |
| topics/idempotency-and-retries.json | `posts[1].digest.tradeoffs.why` | WORD: 'just' -> (cut or only) | A worst case of just below three times is still significant when the rejection of a reques |
| topics/idempotency-and-retries.json | `posts[1].digest.failures` | WORD: 'just' -> (cut or only) | With only the budget for each request, the worst-case growth is still just below three tim |
| topics/idempotency-and-retries.json | `comparison` | WORD: 'just' -> (cut or only) | The worst case of Google with three attempts for each request is just below three times th |
| topics/idempotency-and-retries.json | `lesson.why.outcome` | WORD: 'simply' -> (cut) | After this you can explain why a call that seems to have failed cannot simply be sent agai |
| topics/idempotency-and-retries.json | `lesson.workedExample.steps[3].explanation` | WORD: 'just' -> (cut or only) | Volume then still grows to just below three times the attempted rate. |
| topics/indexing.json | `posts[0].digest.walkthrough[3].explanation` | WORD: 'approximate' -> about | The approximate tree takes a few minutes to calculate and gives about 90% of the possible  |
| topics/indexing.json | `lesson.howItWorks.steps[1].explanation` | LEN: 21 words (max 20) | For an exact match or a range, the database walks from the root to a leaf in a few page re |
| topics/indexing.json | `lesson.workedExample.steps[1].explanation` | LEN: 21 words (max 20) | With an ngram index, each shard answers in about 100 ms at p99 (99 percent of queries fini |
| topics/log-based-streaming.json | `lesson.workedExample.steps[1].explanation` | WORD: 'just' -> (cut or only) | Then it moves the position of the indexer back to just before the bad period. |
| topics/log-based-streaming.json | `lesson.workedExample.steps[4].explanation` | WORD: 'required' -> needed | The records at risk are the records that the required replicas did not confirm. |
| topics/log-based-streaming.json | `posts[0].ageNote` | LEN: 28 words (max 25) | It is here for the idea that the other posts on this page use: a log is the shared record  |
| topics/log-based-streaming.json | `posts[2].digest.constraints` | WORD: 'performs' -> does | The system must tolerate the failure of one cluster and keep clusters at a size that perfo |
| topics/log-based-streaming.json | `posts[2].digest.walkthrough[1].explanation` | LEN: 22 words (max 20) | Stock Kafka has two choices for a message that it cannot process: drop it, or retry foreve |
| topics/log-based-streaming.json | `posts[4].digest.walkthrough[4].explanation` | LEN: 23 words (max 20) | Pinot is active-active and does not replicate between the 2 regions, so the union job writ |
| topics/message-queues.json | `posts[1].digest.walkthrough[0].explanation` | LEN: 23 words (max 20) | It has small mutable metadata, a time before which the queue must not deliver it, a lease  |
| topics/object-storage.json | `posts[0].digest.walkthrough[0].explanation` | LEN: 21 words (max 20) | Since then, capacity has grown 7.2 million times, but seek time only 150 times, because th |
| topics/object-storage.json | `posts[0].digest.walkthrough[2].explanation` | LEN: 23 words (max 20) | Replication costs a lot of capacity but is good for reads, because the system can send a r |
| topics/object-storage.json | `posts[0].digest.tradeoffs.rejected` | WORD: 'basically' -> (cut) | The author found this basically impossible at small scale. |
| topics/object-storage.json | `posts[2].digest.walkthrough[2].explanation` | LEN: 22 words (max 20) | In a cell, the Replication Table maps a bucket to its volume and to the object storage dev |
| topics/observability-and-slos.json | `lesson.workedExample.steps[1].explanation` | LEN: 21 words (max 20) | The workbook says you can get up to 144 such alerts a day, act on none, and still meet the |
| topics/observability-and-slos.json | `lesson.quiz[4].options[2]` | WORD: 'just' -> (cut or only) | A separate network just for trace data, because spans would crowd out other traffic |
| topics/observability-and-slos.json | `posts[0].digest.walkthrough[2].explanation` | LEN: 21 words (max 20) | In the example of the chapter, a typical request takes about 50 ms, and 5% of requests are |
| topics/observability-and-slos.json | `posts[0].digest.walkthrough[3].explanation` | LEN: 28 words (max 20) | An objective states how the team measures it, for example 99% of Get calls complete in und |
| topics/observability-and-slos.json | `posts[0].digest.walkthrough[3].explanation` | LEN: 21 words (max 20) | The chapter says to allow an error budget and not to demand that the service meets objecti |
| topics/observability-and-slos.json | `posts[0].digest.walkthrough[5].explanation` | WORD: 'really' -> (cut) | Users build on what a service really does, not on what it promises. |
| topics/observability-and-slos.json | `posts[1].digest.walkthrough[4].explanation` | LEN: 24 words (max 20) | The workbook says to design for a very low chance of such an outage, for example by a roll |
| topics/observability-and-slos.json | `posts[2].digest.walkthrough[0].explanation` | LEN: 21 words (max 20) | Each piece of work is a span with its own id and the id of its parent, which forms a tree. |
| topics/observability-and-slos.json | `posts[3].digest.walkthrough[4].explanation` | LEN: 21 words (max 20) | This piece had started to add about 10 kB of CSS to the critical path, and this confused a |
| topics/overload-and-cascading-failures.json | `posts[1].digest.walkthrough[3].explanation` | LEN: 22 words (max 20) | The thread says that Copilot Token Service traffic rose from a normal 7K to 9K requests pe |
| topics/overload-and-cascading-failures.json | `posts[1].digest.numbers[1].meaning` | PUNCT: semicolon, dash, !, e.g., i.e. or etc. | Copilot Token Service traffic during the retry loop, against a normal 7–9K RPS. |
| topics/overload-and-cascading-failures.json | `posts[1].digest.failures` | WORD: 'simply' -> (cut) | So GitHub could not simply restore traffic. |
| topics/overload-and-cascading-failures.json | `posts[2].digest.walkthrough[3].explanation` | LEN: 22 words (max 20) | The amplification is either extra work, such as retries and queue growth, or lost capacity |
| topics/probabilistic-data-structures.json | `summary.figures[1].label` | WORD: 'roughly' -> about | Ribbon filters save roughly 1/3 of memory compared with Bloom filters |
| topics/probabilistic-data-structures.json | `thirtySeconds` | WORD: 'roughly' -> about | The 2021 post of Meta says that Ribbon filters save roughly 1/3 of the memory of Bloom fil |
| topics/probabilistic-data-structures.json | `lesson.howItWorks.steps[3].explanation` | WORD: 'roughly' -> about | A well-engineered Bloom filter uses roughly 50 percent more space than the theoretical min |
| topics/probabilistic-data-structures.json | `lesson.howItWorks.steps[4].explanation` | LEN: 21 words (max 20) | The bucket keeps the larger of two values, the stored value and the longest run of zeros i |
| topics/probabilistic-data-structures.json | `lesson.workedExample.steps[0].explanation` | LEN: 24 words (max 20) | The filter of file 1 says "may be present", so the engine reads file 1 and finds K. The en |
| topics/probabilistic-data-structures.json | `lesson.workedExample.steps[2].explanation` | WORD: 'roughly' -> about | A saving of roughly 1/3, as the Ribbon post reports, frees about 10 GB. |
| topics/probabilistic-data-structures.json | `lesson.quiz[2].question` | WORD: 'roughly' -> about | The Ribbon filter of Meta saves roughly 1/3 of the memory of a Bloom filter. |
| topics/probabilistic-data-structures.json | `lesson.exercises[1].tradeoffs` | WORD: 'roughly' -> about | Then a Ribbon-style filter can cut roughly 1/3 of the space for a tiny CPU cost, as Meta d |
| topics/probabilistic-data-structures.json | `posts[0].digest.problem` | WORD: 'roughly' -> about | A well-built Bloom filter still uses roughly 50 percent more space than the theoretical mi |
| topics/probabilistic-data-structures.json | `posts[0].digest.walkthrough[0].explanation` | WORD: 'roughly' -> about | It uses roughly 50 percent more space than the information-theoretic lower bound for filte |
| topics/probabilistic-data-structures.json | `posts[0].digest.tradeoffs.why` | WORD: 'roughly' -> about | Ribbon matched the smooth, hazard-free trade of accuracy against space that Bloom gives, w |
| topics/probabilistic-data-structures.json | `posts[1].digest.constraints` | WORD: 'approximate' -> about | The answer could be approximate, but the error had to be small and predictable. |
| topics/probabilistic-data-structures.json | `posts[1].digest.walkthrough[5].explanation` | LEN: 21 words (max 20) | New functions, such as APPROX_SET, MERGE and CARDINALITY, let a query build a sketch, stor |
| topics/probabilistic-data-structures.json | `posts[1].digest.walkthrough[5].explanation` | LEN: 21 words (max 20) | A roll-up from a server-level table of 1,000 rows to 20 cluster rows needs no second pass  |
| topics/probabilistic-data-structures.json | `comparison` | WORD: 'roughly' -> about | Ribbon has roughly 1/3 less memory and a tiny CPU increase. |
| topics/probabilistic-data-structures.json | `glossary[7].definition` | WORD: 'approximate' -> about | It gives approximate answers to a fixed set of questions. |
| topics/probabilistic-data-structures.json | `mistakes[2]` | WORD: 'roughly' -> about | The Meta post says that Ribbon saves roughly 1/3 of the memory for a tiny increase in CPU  |
| topics/rate-limiting.json | `lesson.howItWorks.steps[2].explanation` | LEN: 21 words (max 20) | If it is over, the system rejects the request, often with an HTTP 429 status (Too Many Req |
| topics/rate-limiting.json | `lesson.quiz[2].why` | WORD: 'just' -> (cut or only) | A fixed window counts requests just before a boundary and just after it in different windo |
| topics/rate-limiting.json | `lesson.exercises[1].tradeoffs` | WORD: 'approximate' -> about | The estimate is approximate. |
| topics/rate-limiting.json | `posts[0].digest.walkthrough[3].explanation` | LEN: 24 words (max 20) | The rate is the count of the previous period, weighted by how much of it is still inside t |
| topics/rate-limiting.json | `posts[0].digest.failures` | WORD: 'approximate' -> about | The estimate is approximate. |
| topics/rate-limiting.json | `posts[0].digest.failures` | WORD: 'just' -> (cut or only) | The post says the team had just started to explore how to protect customers with the limit |
| topics/rate-limiting.json | `posts[0].digest.takeaways` | WORD: 'approximate' -> about | Measure the error of an approximate count. |
| topics/rate-limiting.json | `posts[1].digest.walkthrough[5].explanation` | WORD: 'approximate' -> about | It can approximate a sliding window. |
| topics/rate-limiting.json | `glossary[5].definition` | WORD: 'approximate' -> about | Counts that are approximate or late cause it. |
| topics/real-time-delivery.json | `lesson.exercises[0].answer` | WORD: 'roughly' -> about | About one in a thousand, roughly 400 a second, has news. |
| topics/real-time-delivery.json | `posts[1].digest.walkthrough[5].explanation` | LEN: 22 words (max 20) | It looks up the target node in the registry, sends straight to it and gets a status back,  |
| topics/safe-deployments.json | `summary.figures[1].label` | WORD: 'typically' -> usually | A one-box stage typically serves at most ten percent of requests |
| topics/safe-deployments.json | `thirtySeconds` | LEN: 30 words (max 25) | The 2020 post of Amazon Web Services says a one-box stage typically serves at most ten per |
| topics/safe-deployments.json | `thirtySeconds` | WORD: 'typically' -> usually | The 2020 post of Amazon Web Services says a one-box stage typically serves at most ten per |
| topics/safe-deployments.json | `posts[0].digest.walkthrough[3].explanation` | WORD: 'typically' -> usually | It typically serves at most ten percent of the requests of the Region or zone. |
| topics/safe-deployments.json | `posts[0].digest.walkthrough[4].explanation` | LEN: 24 words (max 20) | One-box stages also use alarms for that single box, because a small share of traffic may n |
| topics/safe-deployments.json | `posts[0].digest.walkthrough[5].explanation` | LEN: 22 words (max 20) | It waits at least 12 hours after the first regional wave, and at least two to four hours a |
| topics/safe-deployments.json | `posts[0].digest.walkthrough[5].explanation` | WORD: 'require' -> need | It can also require a minimum number of requests, such as 100 to one API, before it promot |
| topics/safe-deployments.json | `posts[0].digest.numbers[1].meaning` | WORD: 'typically' -> usually | The most requests that a one-box stage typically serves in a Region or Availability Zone |
| topics/safe-deployments.json | `posts[1].digest.walkthrough[3].explanation` | WORD: 'roughly' -> about | The module allows 200 features, well above the roughly 60 in use. |
| topics/safe-deployments.json | `posts[2].digest.walkthrough[1].explanation` | LEN: 21 words (max 20) | The test content used a wildcard for the 21st field in every instance, so the code never r |
| topics/sharding.json | `posts[0].digest.walkthrough[2].explanation` | LEN: 21 words (max 20) | Each shard is a Postgres view that selects a range of hashed keys from the table that is n |
| topics/sharding.json | `lesson.howItWorks.steps[3].explanation` | LEN: 24 words (max 20) | The database no longer enforces foreign keys (a rule that a row must point at an existing  |
| topics/sharding.json | `lesson.quiz[5].options[1]` | WORD: 'requires' -> needs | Postgres requires it before any data can move to a separate database |
| topics/sharding.json | `lesson.quiz[5].wrong[1]` | WORD: 'requirement' -> need | It was a choice of Figma, not a requirement. |
| topics/stream-vs-batch-processing.json | `thirtySeconds` | WORD: 'roughly' -> about | In its 2020 post, Uber ran its streaming job on a Hive table for a backfill of nine days,  |
| topics/stream-vs-batch-processing.json | `lesson.exercises[1].wrongAnswers[1]` | WORD: 'roughly' -> about | This breaks a sessioniser that expects events in roughly the right order. |
| topics/stream-vs-batch-processing.json | `posts[0].digest.walkthrough[0].explanation` | LEN: 21 words (max 20) | Uber would write old events from a Hive table back to a Kafka topic and run the job again  |
| topics/stream-vs-batch-processing.json | `posts[0].digest.numbers[1].meaning` | WORD: 'roughly' -> about | What the backfill job covers from Hive: around nine days of data, roughly 10 terabytes |
| topics/stream-vs-batch-processing.json | `posts[1].digest.walkthrough[4].explanation` | LEN: 23 words (max 20) | If the source data has a copy in the data warehouse, the platform can switch the source of |
| topics/stream-vs-batch-processing.json | `posts[2].digest.numbers[2].meaning` | WORD: 'roughly' -> about | Backfill speed in production: 24 hours of data take roughly 5 hours |
| topics/time-clocks-and-consistency.json | `summary.figures[0].label` | WORD: 'roughly' -> about | Early PTP showed a roughly 100x performance difference over NTP for commit-wait reads |
| topics/time-clocks-and-consistency.json | `thirtySeconds` | LEN: 28 words (max 25) | I bound the clock error and wait it out, or I count events with a Lamport clock, or I pick |
| topics/time-clocks-and-consistency.json | `lesson.workedExample.steps[3].explanation` | LEN: 29 words (max 20) | The next read carries a read timestamp no earlier than T. The replica holds the read until |
| topics/time-clocks-and-consistency.json | `lesson.workedExample.steps[4].explanation` | WORD: 'roughly' -> about | In the comparison of commit-wait reads at Meta, an early PTP setup was roughly 100x better |
| topics/time-clocks-and-consistency.json | `lesson.quiz[5].why` | WORD: 'just' -> (cut or only) | They note that the counts are low because the nodes had just restarted. |
| topics/time-clocks-and-consistency.json | `lesson.exercises[1].answer` | WORD: 'requirement' -> need | This gives read-your-writes for that user only, which is all that the requirement asks. |
| topics/time-clocks-and-consistency.json | `posts[0].digest.walkthrough[2].explanation` | LEN: 27 words (max 20) | This showed about 3.5 ms for ntpd and sometimes 10 ms. Then Meta used a lab device with it |
| topics/time-clocks-and-consistency.json | `posts[0].digest.walkthrough[3].explanation` | LEN: 22 words (max 20) | In the lab, the offset of ntpd ranged from -10 ms to 3 ms. chrony stayed within -200 µs to |
| topics/time-clocks-and-consistency.json | `posts[1].digest.walkthrough[2].explanation` | LEN: 21 words (max 20) | The precision comes from hardware stamps, so the server does not need to be a tuned C prog |
| topics/time-clocks-and-consistency.json | `posts[1].digest.walkthrough[3].explanation` | LEN: 21 words (max 20) | It relies on transparent clocks, where each switch writes the time that a packet spent ins |
| topics/time-clocks-and-consistency.json | `posts[1].digest.walkthrough[4].explanation` | LEN: 23 words (max 20) | If the connection to a time server is lost, the window grows at a rate that depends on the |
| topics/time-clocks-and-consistency.json | `posts[3].digest.walkthrough[3].explanation` | LEN: 32 words (max 20) | Inside one availability zone, an average w:1 write took 1.25 ms and w:majority took 3.18 m |
| topics/traffic-steering-and-draining.json | `posts[0].digest.walkthrough[0].explanation` | LEN: 26 words (max 20) | The post uses 20 ms from the PoP to the user, 150 ms from the PoP to the data centre and 1 |
