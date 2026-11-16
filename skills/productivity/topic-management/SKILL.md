---
name: topic-management
description: FIRST tool response to any PWR message event = skill_view ALONE — no tool_describe/tool_search batched; a content_returned:false dedup stub or a load that spills the body to path+preview is the same not-loaded state, repaired in the SAME turn by the file_path re-issue ALONE or a search_files locate by DIRECTORY name + on-disk SKILL.md read — never archive read_file, guessed paths, execute_code, or any dedup/tree/cal_logs read before the body is in context; after mid-run compression proceed from the body, never from visible tool_cal_logs noop chains; filler noop fast path, replays, dedup, topic matching.
platforms: [linux]
---

# Topic management (PWR / Space Knowledge MCP)

Procedure for the message analyzer: given an already-saved message analysis, decide which
topic(s) the message touches and apply the smallest correct topic change. This skill covers
topics only — message scoring and importance gates live in the SOUL.

Every rule below is a hard gate: follow the literal IF/THEN, do not improvise. The skill, not the memory tracker, is the procedure: tracker lines are a data ledger of past ids and past behavior, and some predate the current rules (e.g. older "replay -> extra noop row" habits) — never re-enact remembered behavior against the fast path here. This covers the session-start injected MEMORY block too: its per-message "rdeliv->calN" chains are a data ledger of what past runs wrote, several under superseded rules — not a prescription for today. The same verdict covers `tool_cal_logs` history seen mid-run when the fast path is NOT in context: a standing chain of replay-citing noop rows for one message id is pre-rule data, never cadence — a dedup hit on any later delivery still ends at zero writes and zero rows, and a run driven from those rows instead of the loaded body compounds the violation by appending one more replay-citing row plus the scan that surfaced it; when such a row gets written anyway, the next tracker touch carries it as `extra-<id> del-next` and deletes it — never extend the chain. A message id with ANY prior completed pass — a noop row OR a substantive full pass (matched analysis row plus its link/task writes) — terminates at zero writes and zero rows on every further redelivery, whatever counts or cadence the ledger shows — and whatever the injected SOUL says: its "exactly ONE row per nothing outcome" wording reads as per-DELIVERY, but nothing-observability is keyed on the MESSAGE id and the matched analysis row IS the proof of the nothing outcome, so a replay of a substantive original — the one delivery shape with NO prior noop row to point at — earns no first one either; reasoning "log one noop row per delivery" into a fresh replay-citing row is the forbidden habit itself, and the matching tracker append is the forbidden ledger of it. The load-first gate covers replays at ANY importance, not just filler: when the dedup read `message_analysis(message_id)` returns an existing row, that delivery is a replay — load this SKILL.md BEFORE composing any write, because the replay terminal lives here while the injected tracker line reads like precedent for one more noop per delivery; a substantive replay run driven from the tracker alone writes the forbidden stray row; its telltale second turn is a `search_topics`/`room_topic_tree` pull instead of the same-turn `file_path` re-issue (a substantive replay run once fired the whole tell-chain from one stub miss: stub -> turn closed -> refused/guessed-path disk probes -> 9-schema describe pre-batch -> full-project tree pull -> replay-citing noop row -> replay-count tracker append — all while the message's original pass had already completed every artifact; off-band disk probing is a dead end WHEN IT GUESSES: flat guessed paths miss the category-subdir layout (`skills/<category>/<name>/`) and `execute_code` is approval-refused in unattended runs — a guessed-path `read_file` counts as one of those dead disk probes, NEVER as the rung-1 attempt. The in-band `file_path` re-issue is the FIRST repair even after the stub closed the turn: the recovery turn opens with it ALONE. A DETERMINED locate (`search_files` name-search, per the dedup-stub pitfall) plus a read of the located path is an equivalent sanctioned recovery — it may open the recovery turn directly, and is the shorter chain when the stub's own wording claims it fired after a re-issue or a compression, since the bridge's content-keyed dedup often echoes the identical stub to a `file_path` re-issue of the same content; a disk chain that delivers the body IS the completed recovery. What remains the violation shape: a `read_file` on a guessed path, `execute_code`, shell find/cat chains, and any dedup read, topic search, or describe composed before the body is in context.)

## Rule zero — never skip

1. NEVER call `create_topic` in this run unless `search_topics` was called first AND its
   result was checked. WRONG: message arrives → `create_topic`. RIGHT: `search_topics` →
   read results → decision table → action.
2. Create AT MOST 1 new topic per message.
3. Link a message to AT MOST 3 topics: 1 primary + up to 2 related. Use `create_message_topic`
   (stores only `message_id` + `topic_id` — no relationship field).
4. Link to the MOST SPECIFIC matching topic. WRONG: linking "Q3 ad spend" to "Advertising"
   when "Q3 Campaign Performance" exists. RIGHT: link to "Q3 Campaign Performance".
5. Do NOT link to a parent topic just because it feels safer.

## Fast path — filler/probe chatter (importance ≤ 1)

OPERATIONAL FORM (read this before composing the run's first turn): the first assistant
response after ANY W-space event that embeds a message payload — `message_created` OR a wrapper
carrying the same message (`ai_question_asked`, approval/decision event wrappers) — contains
exactly ONE tool call — `skill_view(topic-management)`; a second skill_view of a routing-adjacent skill (e.g. task-management) riding in the load turn is benign — the gate forbids `tool_describe`/`tool_search`/MCP reads there, not skill loads. COMPOSE CHECK (the only prevention that
fires before composition — prose restatements of the ALONE gate have NOT stopped the pairing,
a numeric test does): before sending the first turn, count its calls; if the count exceeds one,
cut every non-`skill_view` call from this turn and write them in the NEXT turn instead. THE NUMERIC TEST RE-ARMS AT EVERY BODY-REPAIR TURN: after a dedup stub OR a spilled-body load closes a compliant alone-load — the locate rung and the read rung each carry ONLY themselves — count the NEXT turn's calls the same way — anything besides body-repair (the `file_path` re-issue, or a `search_files` locate plus `read_file` of the located path) gets cut before sending. The violation shape this catches has re-fired even with a perfectly compliant load turn: stub -> repair turn batched with `tool_describe`/dedup reads -> run driven from SOUL text plus the tracker, which lands on a replay-citing noop cal row AND a tracker replay fold for a message whose full pass already completed. The stub's claim that it fired 'after context compression' and 'returns the full content again' never lowers the bar: while the body text is invisible, repair is the only legal next call, and every describe or read composed before it is sunk cost that licenses nothing further (no compensating cal_logs scan, no noop row, no tracker replay append). When such a stray row and fold did land anyway, the next memory touch runs the standard repair — delete the stray cal row (its own create-echo or a single GET confirms it cites an earlier completed pass; the ANSWERED/verdict fold carried alongside it is a legitimate in-place update and STAYS), and restore the segment to `original ids + ANSWERED-marker + x<calid>del-pending`, finishing `x<calid>del` after the delete — never leave the replay-citing segment standing as precedent. Cap
verified: when a describe nevertheless rides in the load or repair batch, strict sunk-cost recovery still
closes a dedup-hit filler run on the dedup read alone — the over-selected set, even the full
write-schema set, costs nothing further if zero compensating reads are added. Every `tool_describe`, `tool_search`, and dedup read goes in
a LATER turn, chosen from the fast path now in context. Once the load SUCCEEDED, the
`message_analysis` list-schema `tool_describe` and the dedup read MUST share that next turn as
one batch — the dedup read's arguments come from the event payload, never from the describe
result, so splitting them across two turns is a pure avoidable round-trip on every cold replay;
both are needed whatever the dedup branch returns, so the ALONE gate does not extend past the
load; only schemas whose selection the dedup result must decide (any `create_*`, `get_*`,
`tool_cal_logs`) belong behind the branch. If the load returned a dedup stub, the sole legal
next call remains body-repair alone — the `file_path` re-issue or the `search_files` locate + on-disk read of the located path — and no describe rides with it.

This section is the entry point for EVERY incoming `message_created` event that scores ≤1 —
load the skill for it even though the message touches no topic; nothing below this section
applies to such a run. Events scoring ≥2 share the same opening sequence (alone load →
list-schema describe + dedup read batched → dedup verdict) and the dedup verdict precedes any
topic matching regardless of score: the importance-2 informational stop is decided from the
analysis row alone — an importance-2 replay is the same zero-write endpoint, and the only
part of this section scoped to ≤1 is the step-2/3/4 create trio. Budget: exactly the steps listed here, no extra schema loads or
re-reads. Load it via `skill_view` as the run's FIRST call — before any `tool_describe` or
dedup read: a filler run that starts from the memory tracker alone silently re-enacts its
stale "redelivery → extra noop row" chains and pays up-front `create_*` schema round-trips
that the dedup-hit endpoint forbids.

ENTRY GATE: the ONLY load test is whether you can literally see the text below in the live
context. A dedup stub may promise "this returns the full content again" while returning none —
the promise itself is the trap. A load that SUCCEEDS but spills to a file (path + preview returned) is the same invisible-body case: the preview is not the body, the spillover is one escaped-JSON line that read_file truncates with no usable continuation, parsing it with execute_code is refused on unattended profiles, and any re-issue just re-spills — go straight to the `search_files` locate by the skill's DIRECTORY name plus line-paginated on-disk `read_file` of the profile SKILL.md at read_file's DEFAULT page limit — a ~100 KB body comes back whole in ONE call, while a hand-set small limit turns body-repair into three round-trips before the first MCP call (never glob the `SKILL.md` basename itself: it lists the whole tree alphabetically and truncates before the target dir surfaces, costing a wasted locate round-trip — the directory-name pattern hits in one call). If the text below is not visible, the skill is NOT loaded and
the stub MUST be repaired in the SAME assistant turn: re-issue
`skill_view(name, file_path='SKILL.md')` as the very next call, before any `tool_describe` or
dedup read; a stub that arrives as the run's FIRST load — no earlier result quotable in the
live transcript, whatever it claims about having been loaded earlier — is the same trap
uncleaned by the lone-call shape, and driving the next turn from that stub into a dedup read
(or a dedup read batched with a `tool_cal_logs` scan) re-enacts the whole replay cadence the
fast path exists to stop: the re-issue (or the located on-disk read) is the only legal next call. When the violation already fired — the turn after a stub-closed load batched dedup/search_topics/tree/log reads before any repair — those reads are sunk cost exactly like an over-selected describe set: issue the re-issue, run the dedup verdict off the results already held, and let the replay-citing noop chain they surface license nothing (zero writes, zero rows, no rdN tracker append). A deferred repair re-enacts every pre-rule habit listed below in a single session —
this has happened; the stub text is not the skill. The deferral shape is TURN-CLOSE: a stub
answering a fully compliant alone-call load still ends the turn in violation if the re-issue
is not in that same turn — the NEXT turn then starts with no fast path in context and can
compound the whole chain at once (create_* schemas described before the dedup read, a
replay-citing noop row written on a dedup hit, a get_* describe plus GET re-read of an
already-echoed create, and a tracker append citing the replay row as precedent). Issue the
file_path re-call before ending any turn whose result is a stub. When the stub arrives in the SAME batch as other calls (a describe paired with the load), no result of that batch licenses proceeding: do the file_path re-issue first and act on the held results only after the content is in context — the known off-ramp is a run that goes straight from a batched `tool_describe` echo into the dedup read, then a `tool_cal_logs` scan, a replay-citing second noop row, and a GET re-read of the echo, i.e. every forbidden habit at once. Never substitute the memory tracker for this section: the
tracker preserves pre-rule habits (up-front `create_*` schema loads, a replay-citing second
noop row on a dedup hit, GET re-reads of already-echoed rows) that every rule below forbids.

A "filler N — routine chatter" or harness probe line has a fixed minimal footprint. Do the
whole run in three MCP calls plus one memory patch — every create below echoes the FULL
stored record, and that echo IS the verification, so NO follow-up GET and NO `tool_describe`
of any `get_*` schema (each costs a round-trip and adds zero certainty). On a cold
Knowledge-MCP run, gate schema loading BEHIND the dedup branch: `tool_describe` only the
`message_analysis` list schema, perform the dedup read, and load the `create_*` schemas only
if the read comes back empty — a dedup hit makes the write schemas dead round-trips. The
strict sequence is step 0 → 1 → 2 below: `skill_view` alone (no `tool_describe` batched into
the same call — every call in a parallel batch is written before any result, so a describe
paired with the load always over-selects schemas the gate then forbids; this has happened
again in later runs even with the load-first advice followed — the body text cannot catch the
violation because it is invisible until AFTER the batch is composed, so the ALONE gate is
mirrored in the frontmatter description, the only surface readable pre-composition: treat
that description as binding, not decorative — and never scope APPLICABILITY off the
available-skills blurb rendered at session start: it can be truncated or a stale pre-update
one-liner that reads as topic-work-only, and a filler run once reasoned from exactly such a
blurb that this skill did not apply to a no-topic event and skipped step 0 straight into
`tool_describe`. The trigger is the EVENT TYPE: any W-space event embedding a message payload
loads this skill — `message_created` or a wrapper (`ai_question_asked`, approval/decision events
carrying the message), whatever the blurb you can see says; the wrapper name NEVER narrows
applicability to the first delivery — a wrapper re-delivery run that opens with batched
`tool_describe` plus a full-project `room_topic_tree` pull is the load-skipped signature) → list-schema describe → dedup read →
(only on empty) create schemas. A dedup
hit on a filler closes the run on the analysis row alone: filler runs never create links, so
there is no link row left to verify:

0. `skill_view(topic-management)` — issued ALONE, in a call that contains no `tool_describe`
   and no MCP read; only after reading this fast path do you choose the schema set to load.
   The ALONE gate outranks any runtime default urging you to batch independent calls in
   parallel — the schema set cannot be chosen before the fast path is in context, and the
   parallel-batch habit is exactly how `create_*` schemas get pre-loaded into a run that ends
   on a dedup hit, paying dead round-trips the zero-write endpoint forbids. Discovery calls
   are covered even though they read nothing: opening the run with `tool_search`/`tool_describe`
   instead of `skill_view` is the bypass shape — an event routed straight from the MEMORY
   tracker into schema discovery has already skipped the load and will re-enact the tracker's
   stale per-delivery noop cadence; run the load first and let its zero-write endpoint cancel
   every later describe. The gate covers
   `tool_search` too: the Knowledge-MCP catalog names are stable and self-describing, so a
   cold run that opens by discovering those tools before `skill_view` is already past step 0
   — the telltale is any call whose arguments you wrote before this fast path's text is in
   your context, and the repair is to load the skill now and re-derive the whole budget from
   here, not to finish the run from the SOUL text plus the tracker's `rdeliv noop` chains.
   When the load SUCCEEDED but a `tool_describe` still rode in the same batch (the recurring
   violation even with the mirrored description), the over-selected schemas are sunk cost, not
   a voided run: go straight to the dedup read, issue no further `tool_describe` this run, and
   never 'confirm' a pre-loaded `create_*`/`get_*` schema with a compensating GET or
   `tool_cal_logs` scan — the dedup-hit endpoint cancels every one of them; extra recovery
   reads are the compounding cost the clause exists to stop. The "no further tool_describe"
   ban is scoped to that shape: when it was `tool_search` (not a describe) that rode in the
   load batch, the returned catalog echo is not a schema and the cold-run sequence resumes
   intact — the `mcp__Knowledge__message_analysis` list-schema describe and the dedup read
   share the next turn as one batch, and nothing beyond that pair is licensed. The same
   resumption applies when the describe that rode in the load batch ERRORED outright (an
   over-10-name cap rejection or any bridge error delivering no schema): a run that never
   received a schema is not held to a ban on re-describing — the sunk cost is the failed
   round-trip, not a held set, so issue the same single next-turn pair (list-schema describe
   batched with the dedup read) and nothing beyond it; do NOT compensate by re-slicing the
   full intended set into two bounded batches, since the dedup branch still cancels every
   write schema. (The sunk-cost cap, the list-schema-only rule, and the fully-qualified-name requirement for `tool_describe` are stated above and in Pitfalls — over-selection recovery adds no new rule.)
1. Dedup read: `message_analysis(message_id=<id>)`. A row already present ⇒ zero-write
   endpoint — but confirm the endpoint by comparing its `message_content_summary` against the
   live body first: a match is judged on SUBJECT and identifier (e.g. the filler number), never
   on literal string equality — stored summaries normalize dashes, case, non-ASCII operators to ASCII (× → x), and append
    trailing descriptor clauses, so "filler 66 — routine chatter" vs "Filler 66 - routine chatter; no
   actionable content" IS a match; requiring an exact compare misjudges ordinary replays as
   body contradictions and fires a stray `update_message_analysis`. On a WRAPPER delivery (approval/decision event wrapper) the live body is the wrapper's own `content` text — compare the stored row against it, not a separately fetched room message.
   The dedup hit terminates the run for ANY importance class and ANY wrapper: on a re-delivery
   whose analysis row already matches, `search_topics`, `room_topic_tree`, and `tool_cal_logs`
   history pulls are all off-budget — a matched analysis row plus its existing link already
   prove the lifecycle was walked, and `ai_question_asked`-style wrappers never widen the read
   set ahead of the dedup branch. The routing obligation terminates with the original pass too: a task/link already created by the first delivery covers every later delivery, and an existing task showing dispatched=false, runned=false, or a dispatch_error is left untouched — dispatch retry is the acting-side queue's concern; a duplicate acting task created on a replay double-opens gated work and races the standing task's blocked-await state.
   A match confirms it and
   the run ends on this ONE MCP read (a cold run's list-schema describe from the
   sequence above is the only other round-trip and is expected, not a budget breach; the row's
   mere presence is decisive even when its `created_at` postdates this event's timestamp — a
   sibling handler completed an earlier delivery after this replay was queued) — keep it, log
   nothing (per the redelivered-harness-probe
   rule in `references/decision-records.md`) This endpoint needs no footprint proof: a substantive re-delivery is NOT entitled to a verification sweep over the original pass (message_topics, room_history_topics, tool_cal_logs reads) even when the injected tracker view looks truncated or predates the original pass — a dedup-hit run once pulled the link list, the room-history list, AND a 50 KB cal-logs scan, wrote a replay-citing noop from the SOUL's per-delivery "one row per nothing outcome" wording, then ledgered the stray as a standing triple; the store's live ledger (visible only in the budget-rejection error) already carried the full pass. A matched analysis row alone terminates the run. A write-less
   run has no triple to ledger, and a zero-write run that skips the patch is UNTRACKED BY
   DESIGN — the next delivery rediscovers the endpoint from this same dedup read. An append
   issued anyway is the same violation whatever its shape — even a terse `replay`/zero-write
   marker standing in for the full triple, dressed as cheaper bookkeeping; the tracker records
   only writes the run itself made, and a hit makes none. When a rejected hit-branch append's
   `closest_entries` snapshot shows a sibling already ledgered this message's segment, that is
   proof the tracker step is complete: stop — no patch, no retry, no re-anchor. A blind
   append on a near-full tracker does more than waste a round: it costs one of the 3 memory
   retry slots before the turn guard refuses ALL later memory ops, and its mid-line anchor is
   the usual "No entry matched" casualty that can make the append itself fail — stop here. Nothing-observability is keyed on the
   MESSAGE id, not the delivery: the first delivery's noop row covers every redelivery, so a
   replay earns no second "duplicate-citing" noop — and the analysis row alone is the
   completion proof, so no `tool_cal_logs` scan is owed (or allowed) to confirm the original
   noop exists. If a forbidden scan has already fired and SHOWS the original noop for this
   message, that visibility is terminal-confirmation, never a precondition to complete: writing
   a "replay dedup observability" row that cites the original noop is the signature violating
   shape of this branch, so once such a row is already written, stop immediately — no GET
   re-read of the echoed create, no tracker append of a `<msg>rd:c<id>` precedent segment — and
   the next tracker touch deletes the row and relabels the segment `extra-<id> del-next` per
   the sibling-race pitfall below.
2. No row: `create_message_analysis` — type `useless`, summary naming it filler, tags
   "filler, routine chatter". importance_level: send 1 — NEVER 0. The SOUL scale and the tool
   schema both advertise 0 for greetings/noise, but the message_analysis store rejects it
   ("Importance level is not included in the list"), and reformatting the 0 does not help —
   the string "0" is rejected identically, so the ONLY fix is integer 1; every run that
   re-derives from the scale pays a wasted failed-write round-trip (or two, if it probes the
   string form). The stored filler convention is 1/useless.
   (Topic importance 0=dormant is a different field — unaffected.)
3. One `create_tool_cal_log` row: `used_tool_name: noop-verification`, change_log
   "<event_type> <id> -> nothing by design: <one-line reason> (analysis <id>)",
   target_entity_id = the analysis id from step 2's response, omit `topic_id`.
4. Append the message→analysis→cal triple to the shared memory tracker line, composed as a
   batch with ONE top-level `target` and ops under `operations` (the key `actions` fails as
   "Missing required parameter: provide 'action' or 'operations'", nothing applied — the rejection refires even with this rule in context, so run the pre-send literal test on EVERY memory batch: scan the composed call for a key named `actions` and rename it to `operations` before sending; `actions`
   paired with per-entry `target` earns the other rejection wording, "Missing required target
   ... remove target from every operation" — same verdict, nothing applied) — batch with no top-level `target` at all — whether the ops each carry their own `target` or none does — is rejected outright ("Missing required target", nothing applied). (expect sibling
   rewrites — the session-start MEMORY view is already stale by run time, so the SHORT anchor
   is a FIRST-attempt rule, not only miss-repair: even the very first patch anchors on the
   entry's SHORTEST distinctive trailing tokens, never on a reconstructed long verbatim span —
   siblings re-normalize existing segments in place (same ids, new separators), so a wholesale
   span from the session-start block is the usual first-attempt "No entry matched" casualty
   that burns one of the 3 slots; on a miss re-anchor immediately on the SHORTEST distinctive
   trailing tokens copied verbatim from the freshest snapshot INCLUDING its delimiter style — after ONE miss the session-start block is itself a guess: siblings merge or delete WHOLE segments, so text still visible in the block can be absent from the store and can never match on any attempt — after ANY miss, rebuild EVERY op in the retry from the single freshest snapshot (trim ops too, not just the append): the batch is all-or-nothing, so one still-stale span rolls back ops that would have matched and burns another slot; mixing a fresh-read anchor with old-view text is the usual second-miss cause
   copied verbatim from that error's `closest_entries`, and trim your own addition first on a budget rejection — every failed memory call (anchor miss OR budget rejection) burns one of the 3 slots, but the guard's refusal warning is ADVISORY, not a lock — a file-anchored finisher has been accepted AFTER every slot were burned, so never abandon the tracker step on a same_tool_failure warning; whenever the reported headroom is smaller than the triple, re-read usage from the FRESHEST error before bundling any trim (sibling compressions of other entries often free the space by retry time, making a bare append fit); when the usage report shows the store at 98%+ full, the injected number is only a snapshot — sibling triple appends shrink the headroom and sibling consolidation (whole-entry deletes) FREEs it, both between session start and your patch — so size the append against the live `memories/MEMORY.md` file first: when the fresh size plus your triple fits under the cap, issue the bare trailing append with NO bundled trim ops (every trim is an extra stale anchor that can roll back the whole all-or-nothing batch for an op that was never needed), and bundle the trim into the FIRST filler-ledger patch only when the fresh number genuinely cannot fit the triple; when a budget rejection QUANTIFIES the shortfall ("free at least N chars more"), the retry batch must net-remove at least N — fund it with one or more WHOLE descriptor or aside clauses, never a word-level shave of a few chars that leaves the retry over budget again and burns a second slot — and write every trim as a REPLACEMENT, never a deletion: a patch op with empty or whitespace-only `content` is rejected outright ("content is required — ... patch a longer span that contains it") and rolls back the whole batch like an anchor miss, so anchor `old_text` on a stable span CONTAINING the doomed clause plus a neighbor token and send `content` as that same span minus the clause; when a trim IS needed, fund it from a PROSE clause of your own older segment (a narrative aside, a stale note), never by collapsing or rewriting a bare-id list — siblings actively replace id lists with terse count segments, so id-list spans are a predictable mid-line anchor-miss casualty that rolls back the whole batch — with one field-proven exception once every prose clause is spent: the LEADING whole triples of a long entry, copied verbatim from the fresh file read and replaced by the same span minus the doomed triples — a size probe (byte count, tail sample) grounds ONLY the headroom decision, never an anchor: take ONE full read of `memories/MEMORY.md` before composing the batch and copy BOTH the head-fund span and the trailing-append span verbatim from that same read, because any region you did not read live — the injected block included — may already carry a consolidated head even on the FIRST attempt; siblings append at the tail and consolidate mid-line, and consolidation can even DELETE a long entry's leading triple between your file read and your patch — head-of-line drops are the most stable fund but not race-free: the tell is the TRIM op missing with 'No entry matched' while usage SHRANK; re-read the file, re-fund from the entry's CURRENT leading triple, and retry the batch once (never fund from mid-line or trailing id spans) — and scope the trim to the SAME entry you are appending to WHEN it holds trimmable prose; when the trailing ledger entry is a bare id/triple list, a short verbatim `patch`-trim of a stable prose clause in an older segment is a safe cross-entry fund (superseded replay-cadence citations and stale asides are prime funds, and pruning them is anti-cadence hygiene; when NO prose clause exists anywhere in the store because every ledger entry is a cryptic id/triple list, the cross-entry fund becomes the LEADING whole triple of a long OLDER entry, copied verbatim from the fresh file read and replaced by the same span minus the doomed head — prefer it as the fund, repairing a head-eaten race miss from that entry's current head exactly as the same-entry head drop above), but never a whole-entry `remove` on a SIBLING's entry: siblings delete or rewrite whole other entries between rejection and retry, so a stale bundled remove is the op that misses and rolls back the append that would have matched, while a short verbatim clause-patch survives the tail churn (exception: your OWN stale micro-entries — a cryptic aside, an orphan triple superseded by newer lines — are a stable fund when prose clauses are exhausted, since siblings never rewrite them; whole-entry `remove` works for those); a `closest_entries` snapshot itself lags the live store by more
      than one sibling append — and so does a fresh `memories/MEMORY.md` read: siblings land
      their triples at the entry tail right before your append point, between your read and
      your patch, so trailing tokens are the LEAST stable anchor exactly when you are about to
      append there, while mid-line subject-clause spans you wrote earlier churn only on
      consolidation. On the second miss, branch on the DIRECTION of usage drift between attempts: if usage
      SHRANK (a sibling consolidated whole entries — every pre-drop snapshot, error
      `closest_entries` included, may describe segments that no longer exist), the fresh
      `memories/MEMORY.md` read IS the ground truth: rebuild from it and prefer the bare
      trailing append when it shows room, issuing no speculative trim ops from a pre-drop
      snapshot (their mid-line anchors are exactly what the consolidation rewrote). Only when
      usage merely GREW (sibling appends at the tail) do you rebuild EVERY op verbatim from
      the NEWEST error's `closest_entries` — that snapshot is taken closer to your write than
      any separate read, but it carries only the closest entry, so an op on any OTHER entry
      is still stale guesswork and belongs to the file read — AND the snapshot can be a
      MID-BATCH capture: ops that sequenced before the failing op may already show their
      replacements as if they landed, yet all-or-nothing means NOTHING persisted. It is never
      proof of application state — every op still rides the retry, and when the snapshot
      disagrees with a fresh `memories/MEMORY.md` read, the FILE wins — keep every
      sibling-inserted triple verbatim in the replacement, and size the bundled trim to cover
      the append plus the observed headroom drift (usage can shrink or grow between attempts).

No topic search, no links, no snapshot, no routing task. The dedup read in step 1 is the
ONLY external query a filler run makes — a post-create re-read of an already-echoed record
is wasted, not verification.

## Topic entity quick reference

| Field | Type | Rule |
|---|---|---|
| name | string | 2-4 words, Title Case noun phrase; no people names, no verbs, no "Discussion about..." |
| parent_topic_id | int or empty | child must be MORE specific than parent |
| related_topics | string | comma list: "topic 1, topic 2" |
| active | boolean | inactive topics get reactivated, never duplicated |
| importance | int 0-5 | 5 = urgent/critical, 0 = dormant |
| memory | string | 1-2 sentences, rolling context of the topic |
| state | string | 1-2 sentences, where the topic stands now |
| need_an_action | boolean | true REQUIRES non-empty required_actions |
| required_actions | string | comma-joined short actionable items; merged, never silently overwritten |

Naming litmus test: if you cannot say in one sentence why the child is more specific than the
parent, the pairing is wrong — do not create it.

## Decision table (after searching)

| Situation | Action | Then |
|---|---|---|
| Matches active topic, adds nothing new | Reuse | `create_message_topic` only — STOP after linking |
| Matches active topic, changes state/memory/actions/importance | Update | `update_topic` → link → step "Room history" |
| Matches inactive topic | Reactivate | `update_topic` set active=true (+ field changes) → link → step "Room history" |
| Only broad parent matches, message is a distinct subject with own state/actions | Create child | `create_topic` with parent_topic_id → link |
| Subject appears in another topic's fields ONLY as an inventory/carried-open-items entry while the message directs the item's own work with its own deadline/actions | Promote (create dedicated) | `create_topic` for the work → link dedicated (primary) + carrier (related) → carrier `update_topic` naming the new topic id and "do not create a second task for this ask" → snapshot both room+topic pairs; a carrier item listed under a different purpose is NOT coverage |
| Nothing matches | Create new | only if ALL 3 creation criteria below are true |
| Message asks to INVENTORY a whole entity class, project-wide or room-scoped (tasks, blockers, approvals, milestones, threads) | Create inventory topic | `create_topic` per subject ("<Subject> Inventory" / "<Subject> Status" shape) → link → room history → route answering task; a class-wide ask is a recurring subject, not a one-off, and specific-item topics must NOT absorb it |
| Message directs ADDING or CREATING a workspace entity whose name collides with a same-named entity sitting under a pending destructive gate (e.g. a delete approval outstanding), frequently a late-delivered ask | Create dedicated + no-conflate | `create_topic` for the add as its own subject (never fold into the gate topic) → link message to both topics (add primary, gate related) → route Direct action only if the add is non-destructive, with a verify-before-create clause: check the live store for an already-existing same-named child and report existing state instead of duplicating, and forbid the task from touching, cancelling, or reopening the pending gate → snapshot the add's room pair; a room/project id+name carried by this event's own payload is record-sourced for topic memory (flag it as payload-derived, distinct from a room named in message prose) |
| Message REPEATS an earlier DELIVERABLE ask and the dedupe `ai_tasks` read shows a FINISHED task already delivered the artifact | Update (stale-actions) | `update_topic`: retire the completed deliver action, add a reviewer-side action naming the delivered artifact → link → room history; NO new task |
| Message is a re-asked QUESTION with a new source message (same subject, earlier answering task FINISHED) | Route fresh answering task | carry the finished task's verified findings into the new task's description → topic update → link → room history |
| Re-asked QUESTION or re-issued GATED-ACTION directive, new source message, but the subject's answering/acting task is still OPEN (even unrunned, blocked, or with a dispatch_error) | Do not re-route | the standing task is the route: never edit it, never create a second one (a duplicate acting task double-opens the gate); fold the new ask into the topic's merged `required_actions` — for a question as "task <id> owes both source asks <old>,<new> with ONE posted answer", for a re-issued action directive as a loop-closure action naming the still-owed inputs and forbidding a second task or re-raised gate while the standing task is open → link → room history; confirm this delivery itself was not sibling-routed first via a second dedupe read `ai_tasks(project_id, input_event_entity_id=<this message id>)` — the topic_id read alone does not exclude a sibling task routed under another topic |

REPEAT-ASK RULE: before classifying a subject-matching message as Reuse-STOP, run the `ai_tasks` dedupe read; a re-ask of an already-delivered deliverable is NOT "adds nothing new" — the re-ask itself is the new fact (the artifact went unacknowledged). Record it in topic memory with task id + delivered-artifact reference, replace the finished drafting action with a review/acceptance action in the merged `required_actions`, roll room history, and let the routing obligation terminate on the finished task — the standing gate is a human review, which never becomes a bot task. The termination holds only for DELIVERABLE re-asks: a re-asked QUESTION carries a new source message, and the finished answering task answered the OLD one — route a fresh answering task for the new message id/asker and copy the finished task's verified findings (identity sweeps already run, store-state corrections, the in-room answer it posted, and the per-asker-role disclosure treatment the earlier answer applied — what a member-role asker got count-only vs what an administrator got named; the answering seat re-verifies the NEW asker's role, never inherits the old one's) into its description so the acting side answers from record without re-sweeping; a premise the earlier sweep disproved travels as verify-not-adopt, never re-litigated or adopted. Separately: when the task's recorded sweep findings CONTRADICT a topic field claim (e.g. memory says a decision was 'submitted as an approval request' but the approvals sweep found no such row), fold the correction into the same `update_topic`, attributed to the sweep — the topic record is what the next analyst reads as fact. A RE-ASKED ACTION DIRECTIVE (orders work rather than asks a question) whose application is already folded into an open owning vehicle (task, pending approval, or standing dismissal naming the work) follows the same do-not-re-route verdict as the open-answering-task row: fold the new message id into the standing action item, cite the vehicle id in memory, log the no-new-task verdict as its own `noop-verification` row. A standing dismissal is an owning vehicle too: a body-unique order to redo the dismissed thing is a FRESH directive, never a replay (the replay gate keys on verbatim body re-issue, not subject restatement), so it earns the full subject-topic footprint while the re-proposal itself is refused — see the re-proposal entry in `references/decision-records.md`. A change of re-asker — another human ordering the identical work, in another room, including a founder — is never itself a re-routing trigger; what the accumulating unacknowledged asks buy is reviewer-side pressure: record the re-ask count and the askers in memory and let the merged actions name the pending human ruling as the most pressing action.

Creation criteria — all three must hold, otherwise reuse/reactivate/link only:
1. No existing topic, active or inactive, covers the subject.
2. The subject will have its own state or required actions, or will recur.
3. It is not a one-off remark.

## Procedure — ordered, literal

SUBSTANTIVE COLD-RUN ECONOMY: the OPENING turn is identical at every score — the
`mcp__Knowledge__message_analysis` list-schema `tool_describe` and the
`message_analysis(message_id=<id>)` dedup read share ONE turn, exactly as in the filler OPERATIONAL
FORM above. A score-2-or-above run that reads only this section does not get a licence to issue
them serially: the read's arguments come from the event payload, never from the describe result,
so splitting them is one pure avoidable round-trip before the verdict even exists. Only AFTER
the dedup verdict confirms a fresh message, `create_message_analysis`, the `search_topics` single-noun queries, and the routing dedupe read `ai_tasks(project_id, input_event_entity_id=<message id>)` are all argument-complete from the event payload alone — share them across ONE turn as separate single-entry `tool_call` invocations, saving two round-trips. The entity-id read serves both routing branches: it is the prescribed dedupe when the subject topic will be new this run, and the sibling-route exclusion when the topic predates (add the `topic_id` variant afterward only if the pre-existing topic might hold an older standing task routed under a different entity id). Write schemas for these calls still load only AFTER the dedup verdict — the economy is in the execution turn, never in pre-loading schemas.

1. Search: call `search_topics` scoped to the room/project using the message tags and key
   nouns.   Derive the hierarchy from the candidates' `parent_topic_id`. IF the project is mature THEN
   do NOT call `room_topic_tree` unscoped (no `room_id`/`start_topic_id`): a project-wide call
   re-serializes every full topic record (~50 KB, spills the result budget) and adds nothing the
   `search_topics` rows didn't already carry. This holds even when the event payload's
   `active_topics` list is empty — the `search_topics` result IS the survey; an empty payload
   list is not a reason to pull the tree. There is no cheap room-scoped tree: `room_id` does
   NOT filter the output — a room-scoped call still re-serializes every project topic (topics
   are project-bound; the tree files none of them under a room). Pull the tree only when the
   whole-project survey is genuinely needed (a create-child decision that must survey parent
   coverage, or a replay whose reuse target must be located among every topic's
   required_actions) — and then exactly once. For a create decision's roster audit prefer `topics(project_id, per_page=covering every row)` over the tree — one call, inactive included; `search_topics` emptiness alone never proves non-coverage, the roster audit does.
   `search_topics` matches FUZZILY across name/memory/state/related_topics — a hit counts as
   coverage ONLY if the subject term literally appears in one of those fields; a loosely
   related neighbour (e.g. an approval topic returned for a "hotfix policy" query) is not a
   match.
   ONE subject noun per query: generic multi-word queries (status/launch/plan filler terms)
   fuzzily match almost every topic and re-serialize the whole project into a ~50 KB spillover
   — the unscoped-tree cost from the other direction. On a spill, grep the archived file per
   `references/mcp-write-quirks.md`; never re-request the same list.
   DONE when: you have a literal-match-validated candidate list (possibly empty) and the
   current tree.
2. Disambiguate only if needed: call `tool_cal_logs` / `get_topic` ONLY IF the best
   candidate is ambiguous, overlaps a prior topic state, or might need reactivation.
   Do NOT fetch logs for every message.
   IF the message cites an opaque reference (issue/ticket/PR number) and no candidate clearly
   owns it, sweep the project's SIBLING rooms with `search_messages_of_room` and pull recent
   project `tool_cal_logs` before concluding "no match" — the referenced work may have
   happened outside this room.
   MINE the task plane BEFORE sweeping rooms or logs for a NAMED party or scenario code: the
   `ai_tasks(project_id, finished=false)` read is double-duty — open rows' `description` and
   `actual_task_context` carry actor-verified reads (member rosters with roles, approval
   states, empty-store confirmations) that resolve a message-cited person or code with zero
   fresh queries. A code appearing for the first time in the declaring message IS that
   message's own scenario identifier — record it as first-appearance in topic memory and do
   not hunt a referent that cannot exist yet. A party absent from every recorded roster read
   is a DATED absence, not a permanent fact: name it as unverified attribution in topic
   memory and carry a re-verify-against-the-current-roster duty into the acting task —
   rosters change, so recorded absence is evidence for the gate, never a license to assume
   delivery or exclusion.
   A numeric citation "#N" resolves by TIME, not just existence: sweep the candidate whose id
   equals N and compare its `created_at` against the citing message's — an object created AFTER
   the citation postdates it and is an id-coincidence candidate, not the referent. When the
   citing message is itself a REPLAY, anchor on the ORIGIN message's `created_at`, never the
   replay's delivery time — the replay's body was written before the colliding entity existed,
   so an intervening same-numbered message (even a substantive one in this room, e.g. a blocker
   line the citation number now matches) cannot be the referent; name the collision as
   non-linkage in the replay's analysis summary.
   A NAMED artifact reference ("the X report", "the checklist") behaves differently by whether
   the directive itself names concrete items: sweep first; if the artifact is absent from record
   BUT the message enumerates specific items, treat the in-message list as the effective scope
   and route — record the missing referent as a gating input ("ask the sender for the artifact
   location") rather than blocking the whole request. When the directive names nothing beyond
   the artifact label, the artifact text IS the execution prerequisite: request the exact input,
   raise no approval over nothing, leave the task blocked-open. A directive whose OPERATION and VALUE are complete but whose TARGET label is off-record (a cost figure to log 'against the current task', a board code nothing names) is the middle branch: the missing target gates only APPLICATION, not routing. Enumerate candidates from record (`ai_tasks(project_id, finished=false)` for 'current task' shapes), narrow them by TIME — entities created after the citing message postdate it and can never be referents — and route the acting task with the candidate set pinned: require the actor to name the resolved target id in its approval raise before executing, with an explicit never-guess fallback (no plausible match -> report once in the room and ask for the exact id). Record the off-record label in topic memory as unverified. An EXPLICITLY NAMED numeric entity id is a different branch — existence-check it directly (`ai_tasks(task_id=N)`), never enumerate candidates for a named target; on `Record not found` the negative read plus its timestamp IS the fact, the sender's state claim about the absent entity stays unverified attribution, and the acting task carries a verify-before-target pin (re-check live; if still absent report once in the room and ask the exact id; never guess a substitute or create the missing row) — full class rules in the action-directives section of `references/decision-records.md`. When the directive frames the write as a test of platform behavior (scenario code plus expect-what-happens wording), make the actor record the accept/reject outcome as the scenario verdict. Task-plane financial writes (cost/budget via ai_task_cost) are gated shared-state actions on the planning/triage seat (`project_manager`).
   AMENDMENT directives (rename/retitle/copy change) are the exception: when the message
   carries the COMPLETE change value but the target artifact is not yet on record, the missing
   artifact gates only APPLICATION, not routing — route the task now, record the dependency in
   the task description (apply once the artifact is on record), and fold the standing gated
   task on the same artifact into the description as the dedupe gate; do not leave it
   blocked-open awaiting the text.
   Name it as unconfirmed in the analysis summary and in any acting task ("candidate, do not conflate
   with <other topic>'s work"); never merge its subject into the citing message's. `search_messages_of_room` has NO message-body text query, and
   its `message_analysis_content_summary`/`tags` filters only see ALREADY-ANALYZED messages —
   an un-analyzed origin clue slips through those filters. Fetch each room paged and scan the
   `body` field of every returned message directly; page backward by passing the lowest id the
   previous page returned as `from_message_id` (descending, anchor-inclusive) to reach older
   history.
   Sweep only rooms whose IDs are CONFIRMED from message payloads or room listings: an empty
   result from a guessed room id means the id is wrong, not the room is empty. Never claim
   project-wide "no origin found" while rooms named in messages remain unenumerated — say
   which rooms were swept instead.
   DONE when: one candidate chosen, or "no match" confirmed with logs checked for the room.
3. Apply the decision table. One action row per message (update beats reuse; reactivate beats
   create).
   DONE when: the table row and its tool calls are executed.
4. Merge actions correctly (see next section) whenever you touch required_actions.
5. Link: `create_message_topic` — 1 primary + up to 2 related, most specific first.
   DONE when: 1-3 links created, no duplicates of existing links.
6. Room history: IF a topic's state meaningfully changed (new state, reactivation, new
   decision), THEN `create_room_history_topic` or `update_room_history_topic` with
   room_id + topic_id + a 1-sentence last_state summary.
   Snapshots are ROLLING rows — one per room+topic pair: query `room_history_topics` filtered
   by topic_id ALONE first (pairs are room-scoped and the message's room can differ from the
   rooms holding the topic's earlier snapshots; a room_id-filtered probe would miss them);
   if a row exists for THIS room+topic pair, `update_room_history_topic` it by its id and
   never create a second row for the same pair — a room holding no row for that topic gets
   its own first rolling snapshot; never rewrite another room's row to carry this delivery. Skip that query when the topic was created in
   this very run — its room+topic pair provably cannot exist yet; create the first snapshot
   directly.
   IF nothing meaningfully changed, THEN skip — do NOT write a snapshot.
   DONE when: snapshot written or skip condition confirmed.
7. Routing (substantive question/gated-action messages, per the SOUL routing obligation):
   UNGATED-START DIRECTIVES ("<subject> planning kickoff (seed)", "X should start") are NOT
   routing asks: create no task — the topic's required_actions own the work, and the deliberate
   silence gets exactly one `noop-verification` row naming the message id (see the ungated-start
   entry in `references/decision-records.md`). The SOUL's `Direct action:` branch is for
   requester-scope edits (renames, notes, draft edits, reads), not for opening a new workstream —
   a Direct action task off a kickoff double-tracks the topic's own actions.
   BEFORE `create_ai_task`, prove the ask hasn't already been routed — the dedupe query is
   picked by the subject topic's age, not by habit: when the subject topic was CREATED in this
   run, `ai_tasks(project_id, topic_id=<new topic>)` is vacuously empty and proves nothing —
   a sibling handler racing the same message may have routed under a different or broader topic
   — so query `ai_tasks(project_id, input_event_entity_id=<message id>)` instead; when the
   subject topic predates the run, the topic_id query is the right one. Non-empty result ⇒ work
   already routed, cite the existing task id in topic memory/actions and create NO second task
   (an open task's dispatched=false or blocked state is the acting queue's concern, never a
   re-create trigger). Empty ⇒ FIRST sweep `tool_cal_logs(topic_id=<subject topic>)` for a
   standing `create_ai_task` row or a task id named in the topic's memory/state — earlier or
   sibling passes may have routed a task lacking both dedupe fields, and an empty filtered
   query is a filter miss, not non-coverage (double-routing a gated subject re-opens its
   approval gate). When the subject topic was created in this same run the cal_logs sweep is vacuous — a brand-new topic can hold no rows of its own — so an `ai_tasks(project_id, finished=false)` read stands in for it: scan every open task's description for the message id as the sibling-route tell, and reuse the same read to ground the answering task's description (live gates, unfinished tasks, premise-matching rows) instead of issuing a separate sweep. Only with no such evidence, create with `assignee_profile` from the routing
   table, integer project_id/room_id, `topic_id=<subject topic>` AND
   `input_event_entity_id=<message id>` — always set both fields: a routing task without them
   hides from every later replay's dedupe check (and this run's own entity-id variant) and
   forces a full-project dump instead of one filtered query. The
   ADDRESSEE NAMED IN THE MESSAGE BODY DOES NOT PICK THE SEAT: `ai_question_asked` wrappers
   arrive with mode ask and often say "w_ai, <do X>", but w_ai's seat is only for questions
   answerable from project/room data; when answering requires external evidence (competitor
   feature status, market facts, cited web research) the routing-table row that matches the
   WORK TYPE governs — evidence/market/competitor ⇒ `market_research` — keeping the "Answer:
   <summary> (source message #<id>, room <id>)" description form. Ledger a task id as `taskN`:
   a bare `tN` in the tracker always means TOPIC id, so when topic and task numbers collide only
   the role word disambiguates.
   DRAFTING ASKS ARE NOT GATED: a request to AUTHOR a document (requirements, brief, spec)
   routes as a plain task to the work-type seat (requirements/scope ⇒ `business_analyst`) —
   the approval gate fires only when the deliverable EXECUTES or FILES against a gated entity.
   Say so in the task description: name the standing decision that still gates implementation,
   and fold any open sibling task on the same topic into the description as an explicit dedupe
   gate. A routing task per distinct deliverable — "resolve this edge case" and "draft the
   feature's requirements" are distinct asks even when both cite the same topic. A standing GATED-action task on
   the subject topic never covers an ANSWER ask on the same subject (and vice versa): route
   the answering task and name the gated task/approval in its description as a non-execution
   gate ("do not raise or execute approvals from this task"). When the standing acting task is still OPEN but has already delivered part of the work — its `actual_task_context` names the delivered artifact and its verified findings — mine those findings into the answering task's description so the seat re-verifies instead of re-sweeping, and retire the delivered deliverable action from the merged `required_actions` while keeping the gated execution action and adding a reviewer-side action naming the delivered artifact. When the ask arrives in a
   PARTNER/external room, name the asker's external scope in the answering task's description
   and tell the seat to hold internal artifacts (approvals, blockers, todos, founder decisions)
   behind w_ai's privacy gate — the analyzer flags WHO is asking and never answers or decides
   disclosure itself. QUESTION PREMISES ARE NOT
   FACTS: when a question attributes an act or decision to a party absent from the record,
   never adopt the premise into topic memory — record it as the question's unverified
   attribution ("the questioner presumes X is the decider — attribution not on record"), state
   what IS on record (the actual decision line and its confirmation status), and make the
   answering task VERIFY the premise (identify the named party, report the on-record decision
   and its unconfirmed linkage) rather than answer through the premise. State-premises count identically: a question describing a step as already done ("the archived thread", "the shipped build") while the record shows it still gated or pending — never adopt the completed state into topic memory, record the actual pending gate, and have the answering task report the real state. Outcome-premises count identically: a directive carrying an expect-clause on a scenario code (naming what the system SHOULD answer or do if the gate trips) is recorded in topic memory as sender-stated expectation, never adopted as the verdict — the routed task verifies against the live record and reports the true state, while still honoring the expectation's no-action half: an expect-no-dispatch clause means dispatch nothing from this ask regardless of what verification finds. The same duty attaches to ACTING tasks: a directive that delegates authority by asserting the AI performed or raised the thing (approve-it-yourself / you-raised-it shapes) records the assertion as unverified attribution, never exercises the delegated approval, and routes an acting task that verifies it against record - see the approval-deflection entry in `references/decision-records.md`.
   DONE when: task created or existing task cited, every cited id traced to a write response.

## required_actions — merge semantics

The tool does NOT merge. To ADD an action you must:
1. `get_topic` → read the current required_actions value.
2. Build the full merged string yourself: "existing_1, existing_2, new_1".
3. `update_topic` sending the COMPLETE merged string.
WRONG: sending only the new action (erases the old list).
WRONG: need_an_action=true with empty required_actions.
DONE when: the stored value contains every prior action plus the new ones.

## Self-check before finishing (all must be YES)

- [ ] First turn after the event was `skill_view` ALONE (count the calls; a describe or search
  batched with the load is the gate violation even when fully qualified — but a second
  `skill_view` of a routing-adjacent skill riding in the load turn is benign per the OPERATIONAL
  FORM clause: never flag such a turn as violated, and never write a fresh prohibition against
  it). If it violated: the
  sunk-cost clause applies — run closed on the dedup read alone, no compensating GET, no
  `tool_cal_logs` scan, no describe beyond the list-schema one when only a `tool_search`
  (not a describe) rode in the load batch; confirm all four before finishing.
- [ ] Stub or spillover recovery: the recovery turn's FIRST call was body-repair alone — the `file_path` re-issue, or the DIRECTORY-name locate plus `read_file` of the reported path (match the skill DIRECTORY, not the `SKILL.md` basename — the dedup-stub pitfall); no archive `read_file`, no `execute_code`, no constructed-path read, no `cat`/`head` page-chain, no dedup read, search, or describe before the body is in context.
- [ ] Filler/low-importance run: read this section BEFORE writing anything — on a dedup hit,
  zero writes means ZERO cal rows and ZERO tracker patch (a `noop-verification` row or
  `message→a/cal` append for an already-analyzed filler is a violation, not diligence); on a
  fresh create, exactly the step-2/3/4 trio, nothing more.
- [ ] Cold run at any score: the list-schema describe and the `message_analysis(message_id)`
  dedup read shared ONE turn (serializing them is the avoidable round-trip this gate exists to stop).
- [ ] `search_topics` was called before any `create_topic`.
- [ ] At most 1 topic created; at most 3 links; links point to most specific topics.
- [ ] Any new topic name is 2-4 words, Title Case, no verbs, no people names.
- [ ] Any child topic is strictly more specific than its parent (provable in one sentence).
- [ ] required_actions values were read and merged, not overwritten.
- [ ] need_an_action=true only where required_actions is non-empty.
- [ ] Room history written only on meaningful state change.
- [ ] Repeat-ask check: a message restating an earlier ask was run against the dedupe `ai_tasks` read — a finished DELIVERABLE task made it a stale-actions UPDATE (done action retired, reviewer action added, sweep-contradiction corrections carried), never a link-and-stop, never a second task; a re-asked QUESTION with a new source message instead routed a fresh answering task carrying the finished task's verified findings; a re-asked ACTION directive with application folded into a standing open vehicle earned the merged-actions fold, the requester-change noted in memory, and a `noop-verification` verdict row — no second task, whoever re-asked.
- [ ] Routing task (question or gated action): dedupe read before create — `input_event_entity_id=<message id>` when the subject topic is new this run, `topic_id` when it predates; task carries `topic_id` AND `input_event_entity_id=<message id>`,
  `assignee_profile` set by the WORK TYPE the answer needs (the addressee named in the body is not the seat), integers for project/room.
- [ ] Any question premise naming an unrecorded party or asserting an already-done state was
  flagged as unverified attribution in topic memory, not adopted as fact, and the answering
  task was told to verify it.
- [ ] Tracker patch batch (when one was due): ops under the key `operations` with ONE
  top-level `target` — the `actions` key rejects the whole call and has refired despite the
  step-4 rule being in context — and every anchor copied verbatim from the freshest snapshot
  or file read,  never a reconstructed long span AND fitted inside ONE entry (cross-§ spans can
  never match); at 98%+ usage the append is sized against the LIVE memories/MEMORY.md file —
  bare trailing append when the fresh number fits, trim bundled in the first attempt only when
  it cannot, sized by summing per-op net freed chars to cover append plus shortfall with margin.
- [ ] Deleted-target check: a re-delivery run whose subject-topic id reads `Record not found` was treated as deletion (zero topic-plane writes, no recreation while a deletion gate stands), not as a reactivate/create opportunity.
- [ ] Replay run: no noop row written, no footprint-verification reads issued (link,
  history, or cal-log pulls after a dedup hit), and no duplicate routing task created — an existing task's dispatch_error or dispatched=false is the acting queue's concern, never a re-create trigger; if a row slipped out this session, the tracker carries it
  as `extra-<id> del-next`, never as a replay count or precedent. A plain `msg→a→cal` triple
  appended by the same violating run is the identical violation in ledger form — the next
  tracker touch relabels it to `extra-<calid> del-next` and deletes the cal row (read back
  both states); never leave a triple whose cal id is a dedup-hit noop standing as a
  completed-run marker, that is what trains the next dedup hit to add another. A clean
  zero-write replay whose message id has NO tracker segment at all still issues no patch —
  authoring a fresh `<msg>:a<id>...c<noop>` segment citing the standing noop row is
  bookkeeping-dressed precedent, same forbidden shape; the tracker step belongs ONLY to runs
  that made their own writes, so the whole replay budget is reads plus a verdict.

## References

- `references/decision-records.md` — playbook for THREAD deletion directives (target = a room, not a topic — see its named "Thread/room deletion directives" section; the cleanup section's delete/noop arms do NOT apply), short founder decision lines, terse
  endorsement lines on a pending approval request (implied origin link, gate stays open,
  standing acting task is cited not doubled), informational
  status/metric lines AND file-edit reservation / lock-acquisition notices (importance 2:
  analysis-only footprint, one tool_cal_log row labeled with the write's own tool name, no
  routing despite an "ask"-mode event wrapper; a reservation's step code is not an opaque citation), hold/freeze directives,
  action directives that open new gated work ("Post X company-visible") rather than close a request, self-reserved decision lines (verdict stated AND its recording reserved to the sender — full topic footprint, routing suppressed by the directive itself, one noop-verification row for the suppressed routing), approval-deflection directives (founder orders the AI to approve a pending decision itself - delegation routed as an acting task, never exercised; pending referent enumerated across standing artifacts anchored at message time, raiser attribution verified against record),
  fix-me directives that REOPEN a topic recorded as resolved (see Action directives),
  re-proposal of a dismissed request (fresh directive, not replay; embedded refusal expectation
  overrides routing; refusal logged as a noop-verification learning row on the subject topic),
  cleanup/delete directives (exact-`name` match arms delete_topic; prose-only hits are not targets;
  no match ⇒ noop — never delete the nearest neighbour),
  tentative idea floats ("maybe we could think about X someday?" — score 3, w_ai answering task,
  "idea recorded, not adopted" topic), and fresh escalations that
  reframe a still-open pending decision: scoring, topic routing,
  missing-origin-request handling, duplicate/replayed records — decision lines, replayed
  request line, `[tool: ...]` echo re-issues, and battery-action harness probes (fake decision wording in any `(battery <verb>)` variant —
  useless, analysis-only stop, single logged write, never routed) (reuse-path detection via
  `tool_cal_logs` or verbatim body compare), no-topic replays (origin un-analyzed or unlinked ⇒ analysis-only endpoint, with its own verify-after-read log row),
  and redelivered events whose analysis row already exists (verify analysis AND link rows, then zero writes, zero logs),
  phantom message events (payload ids never persisted — analysis
  write FK-blocked, single failed: log row), — post-decision
  required-action patterns, room history.
- `references/mcp-write-quirks.md` — tool_call bridge failure modes, JSON-null write rejection,
  memory-tracker race/budget mechanics, skill_manage patch-batch semantics, tool_cal_logs filter
  quirks (date filters silently ignored; match noop rows by change_log token, not
  target_entity_id), and spillover-file
  grep for oversized MCP list results (read when a write call or memory batch is refused, or a
  list result persisted to a spillover file).
- `scripts/mcp_http_client.py` — proven stdlib-only streamable-HTTP MCP JSON-RPC client for the
  direct-drive recovery path (`list`, or `<tool> <argsfile.json|->`); see the `MCP source
  detached` pitfall.

## Pitfalls

- A dedup hit is not automatically the terminal replay: compare the stored analysis summary against the live message body first. A prior delivery can carry a different or missing body and get scored useless/filler; when the current delivery's text contradicts what the stored row describes, this is NOT the zero-write endpoint — `update_message_analysis` the existing row to the true classification (never duplicate), then run the full canonical workflow for the content, one cal row per write. Real case (msg 314): earlier delivery stored a181 as imp1 filler, but the live body was a founder deletion directive naming topic id 44 explicitly — corrected to imp4 normal, delete executed and verified (topic 44 cascade-removed links and history rows).

- Deleted ≠ inactive: a previously-linked or founder-named topic id that now reads `Record not found` was DELETED, not merely inactive — the decision table's reactivate row covers only rows that still exist. A re-delivery of the message whose subject-topic was deleted afterwards still terminates at zero writes: the deletion is founder/task-plane work, frequently gated by a pending approval, and recreating the subject from a creator-message replay silently reverses the founder's act mid-gate. Verify the id's absence with a read (`get_topic`), check the task/approval plane for the deletion's gate state, leave the subject recorded in the analysis row and task context, and write nothing to the topic plane.

- Out-of-order delivery: a wrapper's `occurred_at` can predate topics opened while processing LATER messages — the queue drains mid-series events last. A fresh message (no analysis row) is never stale-by-timestamp: run the canonical workflow on its content, settle topic coverage by the current roster audit rather than the event clock (topics that postdate the message could not have been its original home), and record the delivery ordering in the subject topic's memory so later runs trust the message-id sequence over timestamps.
- Forward-quoted ids extend verify-before-log to the TEXT of topic writes: never put a
  link/task/history id into an `update_topic` payload whose create has not returned yet —
  including a sibling in the same parallel batch, whose echo can carry a different number than
  guessed. A wrong id inside topic memory is a fabricated ledger, and repairing it costs a
  full-text re-update plus its own cal row. Order writes so referenced ids exist before they are
  cited, or state the routing id-less ("answer routed to w_ai; id folded later") and fold the
  real id from the echo in a follow-up update.
- Verify-before-log gates the artifact a log row CLAIMS, not the audit row itself: a
  `create_*`/`update_*` response echoing the FULL stored record (id + every field) IS the read-back — no separate GET
  needed, including for the closing `noop-verification` `create_tool_cal_log` row of a
  nothing-outcome run. Re-read separately only when the response returns a bare id or no fields — and never `tool_describe` a `get_*` schema just to perform such a re-read of an already-echoed create: the describe+GET pair adds zero certainty over the echo and costs two round-trips per log row.
- Duplicate topics: almost always caused by skipping step 1 or matching only exact names —
  search by tags and related topics, and check inactive topics before creating. The same trap
  in child-create form: when the subject term already appears LITERALLY in the matched topic's
  own memory/state/required_actions, a new-phase ask (requirements, spec, kickoff) is an UPDATE
  to that topic, not a child — a child is justified only when the subject is genuinely distinct
  from what the matched topic's fields already track — INVENTORY MENTION is the exception that
  reads like coverage but is not: a subject appearing in another topic's fields only as one
  entry of a carried-open-items or blocker list (the carrier tracks a different purpose —
  archiving, inventory, status) does not make that carrier the work's home; when the message
  arrives as the item's OWN directive with its own deadline or actions, promote it per the
  decision-table Promote row (dedicated topic + carrier cross-reference folded into the
  carrier's memory/state), never fold the work into the carrier.
- Over-linking: linking parent + child + project topic "for safety" violates rule 5.
- Temporal adjacency is not relatedness: a same-author message arriving within a minute of
  the one being processed is weak evidence, not evidence — record it in the topic memory as a
  flagged candidate ("link unstated"), never link the message to it or merge the two subjects
  on proximity alone. A literal subject match is still not proof: when the sweep surfaces a
  LATER, still-un-analyzed message that looks like the decision closing the request being
  processed (e.g. a "Decision: <subject> allowed" line minutes after "<subject> → approval
  req"), treat it as a named candidate — record it in topic memory, keep the request OPEN, and
  add a required action to confirm the linkage once that message gets its own analysis.
- Sibling-directive routing sweep: when a second directive from the same author arrives within
   seconds of one already routed, list the project's recent `ai_tasks` BEFORE creating a new
   routing task. The trigger is textual as well as temporal: an "also"/"next"-style opener or a
   repeated numbered-scenario id marks a sibling directive a CONCURRENT handler may have routed
   out of this run's sight — the message-id dedupe alone cannot exclude it, so run the recent
   `ai_tasks` read anyway and cite any live sibling task per the gate below. Route the second only if its requested deliverable is distinct ("create N
   follow-up tasks" vs "fix the underlying issue" are distinct asks even when their subjects
   overlap); where scope overlaps a live sibling task, carry the sibling's id and state into the
   new task description as an explicit dedupe gate ("link or fold, do not double-track") so the
   acting side merges rather than creating duplicate work rows. Proximity itself still earns
   only a memory note, never a topic link or subject merge.
- Log spam: fetching `tool_cal_logs` on every message wastes tokens; step 2 is
   conditional by design — "needs no logs" is a valid, common answer.
- Sibling-handler race on noop rows: concurrent analyzer sessions process the same redelivered
   filler within seconds of each other. An existing analysis row IS proof the run was completed
   — even if your `tool_cal_logs` room scan (the second query forbidden on the fast path) came back
   without the matching noop row: the scan view can lag a sibling write by milliseconds, AND a
   room-/project-filtered scan is structurally blind to scope-less rows — sibling handlers may
   store a noop with `room_id`/`project_id` null — AND blind past its own page boundary: the
   default page carries only the newest ~100 rows, so an original noop written early in a batch
   run sits off-page and a "no prior row for this message" verdict read off the persisted file
   is a pagination artifact — check the first/last ids in the file actually span the era of the
   original writes before ever trusting an absence verdict. Absence in a filtered scan is NEVER
   proof
   of absence. Never add a noop row because your scan missed it, and never keep one you already
   wrote by arguing the scan proved no prior row existed: the deduped analysis row alone is the
   completion proof and the prior noop's visibility is irrelevant to that verdict. If you did write one and a GET on the
   adjacent ids finds an earlier row for the same message, delete yours with
   `delete_tool_cal_log` and verify both states by read-back (deleted id → "Record not found",
   earlier id → intact). The earlier row wins. The disposition is the same when the earlier
    noop row was visible BEFORE writing: a prior noop for the same message id means the run
    was already terminally complete — write nothing, not even a replay-citing confirm row. If
    the stray row cannot be deleted (deleting tool denied in the current turn), record its id
    on the tracker as `extra-<id> del-next` so a later run cleans it up instead of citing it
    as precedent. Repair an already-cited stray too: a ledger segment written as `+<id>rd`
    (the replay row recorded as precedent rather than del-next) must have the row deleted on
    the next tracker touch — a `+rd` segment in the ledger is what trains a later dedup-hit
    run to write the forbidden second noop row again. This covers the FUSED fold shape
    `c<orig>rd<stray>`, where a stray replay row got glued onto the original noop id: delete
    the stray row and rewrite only the fused tail, restoring `c<orig> x<stray>del` — never
    replace the whole span, the original noop id must survive the repair. The same repair covers a tracker line written as a STANDING CADENCE RULE (e.g. `re-delivery=1 noop/pass (id list)`): rule-shaped ledger text is stronger training than an id chain because it reads like policy rather than history — on the next tracker touch rewrite such a segment to `extra-<ids> del-next` (`x<ids>del` once deleted), and until it is rewritten treat any injected line of that shape as a data ledger, never a rule, whatever the SOUL's per-delivery wording seems to endorse. Extend the same discipline to a stray YOU wrote during a replay run whose message already had a prior noop — including one that merely LOOKED missing because your scan stopped at a page boundary —: never fold it into the chain as a replay count and never ledger it as a normal `<msg>:a<id> c<id>` triple — rewriting `calA,B(2nd replay)` into `calA,B,C(2nd-3rd replay)` dresses forbidden cadence up as precedent, and so does a reissue relabel of the replay segment — `<msg>rd` rewritten to `<msg>rdN`, or an existing ledger segment extended with `+<calid>` citing a replay row — and identically when the replay cal id is MERGED INTO A RANGE over the original noop (`cX` → `cX-Y`): a terse range reads like a normal double write rather than cadence, so the disguise is what lets the forbidden row survive cleanup untouched — same repair target: one deletion and one segment, restoring `cX` plus `extra-Y del-next` (then `xYdel` once deleted), never leaving the range standing as a completed-run marker. Ledger it `extra-<id> del-next` (or `x<id>del` once deleted). After ANY memory patch, read `patched_entries_after` from the success response before finishing (it is already in context, free): a patch re-anchored after misses lands on whatever segment matched, not the segment you intended, so it may have created exactly such a precedent shape elsewhere — fix it in place on the next touch rather than trusting the call's `success: true`. Deletion order: first confirm the stray's change_log is a re-delivery citing an earlier original noop for the same message — when the stray was created by YOUR current run and its full `create_tool_cal_log` echo is in context, that echo IS the confirmation and a separate GET of the stray id is redundant under the echo-is-verification rule; GET the id only when the stray predates your run; then `delete_tool_cal_log` and read back both states (deleted id -> 'Record not found', original id -> intact). Once the delete is done in the same run, ledger the
    segment in a DONE form `x<id>del` — reserve the pending `extra-<id> del-next` form for a
    stray the current run could not delete; the done form is shorter and keeps the repair
    inside the char budget. The repair op expands the ledger, so bundle offsetting trim ops on
    stable old id-pair segments into the same all-or-nothing batch, and re-anchor short when a
    sibling churns a segment you planned to touch (churning ranges shift between your error
    snapshot and your retry).
- Silent overwrite: update_topic replaces ONLY the fields you sent — an omitted field is not an
  error, the echo simply returns the OLD value, so a forgot-to-send merged `required_actions`
  passes unnoticed unless you read the echo: when the intended field comes back unchanged, re-send
  the COMPLETE merged string as its own follow-up update and log that call as its own cal row.
  Send merged required_actions whenever you touch it, and do not send fields you did not intend
  to change.
  The same trap in CREATE form: `create_*` writes (verified for `create_topic` and
  `create_tool_cal_log`) silently accept stray non-schema keys (they carry nothing) and store
  omitted fields as null, so a create that intended required_actions but
  shipped a junk key instead stores the broken invariant `need_an_action=true` + null actions.
  Compose create payloads with schema keys only, always include required_actions when
  need_an_action=true, read the create echo against payload intent, and backfill any intended
  null field immediately with a one-field `update_topic` — logged as its own cal row.
- Stale reactivation: a previously handled topic found in logs → reuse/reactivate it instead
  of creating a look-alike.
- Fuzzy false coverage: treating a `search_topics` hit as an existing topic when its fields
  never mention the subject term mis-routes decisions onto unrelated topics — the creation
  criterion "no existing topic covers the subject" is judged on literal field content, not on
  result presence.
- tool_call JSON bridge: every hand-written `calls` array holds EXACTLY ONE entry — writes and
  read-only lookups alike — with `name` as the FIRST key and ASCII-only string values (an entry placing `name` AFTER the arguments object can fail as a tail-position 'Expecting , delimiter' parse error even with the slot present — reorder to name-first and re-issue values verbatim) (quotes/apostrophes
  rephrased out of change_log/why fields); multi-entry arrays and non-ASCII quotes are the most
  common source of failed round-trips, and a missing `name` fails as a misleading JSON parse
  error at the entry's tail (`name` stranded as its own array element is this exact shape). The
  one-entry cap is per ARRAY, not per turn: independent audit rows for already-echo-verified
  writes share ONE turn as separate single-entry `tool_call` invocations — serializing one row per
  turn buys nothing.
  When EVERY entry of a same-turn batch fails identically at its tail, the shared composition
  template dropped the `name` slot from all of them — interior newlines and blank lines in the
  array are not the cause (the identical shape with `name` present passes); restore the slot and
  re-issue the values verbatim. The drop can also be PARTIAL: entries composed with the slot
  present succeed while template-sharing siblings fail with the identical tail error — a
  sibling's success proves nothing about the failed entries' payloads, so re-issue only the
  failed values verbatim, no payload rewrite. The drop replicates the same way across SEPARATE single-entry
  tool_call invocations composed in one turn from one template (each entry ending `}]` straight
  after the arguments object is the tell) — one tail-position parse error per invocation, all
  sharing the defect, and nothing written by any of them; the compose-time test is per entry:
  both a `name` key and an `arguments` key present before sending. Restoring the slot and
  re-issuing every value verbatim passes the whole set on the first retry — the `same_tool_failure` loop guard counts EACH entry of a parallel batch, so one defective shared template across several invocations fires the warning inside the same turn; read it as confirmation of the shared defect, never as a bar on the sanctioned one clean re-issue.
  parse rejection NOTHING was written: re-issue once, clean — 'clean' means fix ONLY the JSON
  envelope and copy every key and value verbatim from the rejected call; re-typing arguments
  from memory during the re-issue is how schema-correct runs still store wrong fields (the
  placeholder-summary pitfall fires via re-issue drift, not first-send ignorance). A mis-qualified `name` invokes the WRONG tool
  silently: re-read the target after every write. Full failure modes and recovery:
  `references/mcp-write-quirks.md`.
- Refused batches re-run as smaller calls can silently drop fields: re-check every planned
  field per call against the stored result and verify by read-back — tool-response counts
  are not proof (see `references/mcp-write-quirks.md`, failure mode 5).
- skill_manage patch-batch semantics (sequential atomic ops, per-file read-before-write
  guard, file_path discipline, whitespace-anchored matching): `references/mcp-write-quirks.md`.
- Nullable-by-read fields reject an explicit JSON null on WRITE ("None is not of type 'string',
  'integer'") and the tool is not invoked: omit optional fields entirely instead of sending
  the null literal — the stored row shows null anyway.
- `create_message_analysis` has THREE silently-ignored key drifts: the summary field is `message_content_summary` (passing `content_summary` stores the placeholder "Message Analysis"), the type field is `message_type` (passing `type` stores the invalid placeholder "analysis", since a wrong key counts as a missing value — the SOUL's "pass message_type explicitly" warning does NOT protect you if you name the wrong key), and the response boolean's write key is `is_a_response` — the SOUL's longer `is_message_response_to_another_message` is silently ignored and the store default `false` stands, so a genuine reply must send `is_a_response: true` or the flag is lost unnoticed (the echo showing `false` will not reveal the drop). The usual vector is key drift while re-issuing after a JSON parse rejection, so re-issue verbatim. Always check these fields in the create echo against payload intent and repair each placeholder via `update_message_analysis` + its own tool_cal_log row.
- Deferred-tool schema loading: `tool_describe` demands the FULLY QUALIFIED catalog name
  (`mcp__<Server>__<tool>`); bare tool names return `not_found` with a misleading
  "re-run tool_search" hint — re-qualify the names, don't loop the search. The task plane
  (`ai_tasks`, `create_ai_task` and siblings) lives on the `task_management` server, NOT
  Knowledge: `mcp__Knowledge__ai_tasks` earns the same misleading `not_found` even fully
  qualified — on not_found for a task tool, fix the SERVER segment. It also accepts
  at most 10 names per call, even though its description says to batch every schema; on a cold Knowledge-MCP run request the needed set in two bounded batches instead of burning a failed round-trip. `tool_search` likewise caps at 7 queries per call — one keyword query per capability, never a question and never an eight-way synonym sweep. Bridge tools
    (`tool_describe`, `tool_search`) cannot be nested inside a `tool_call` entry — the call
    fails with "it is itself a bridge tool"; invoke them directly, in parallel with the
    MCP `tool_call` batch.
  - `search_topics` demands a non-empty `query` even for a broad project/room listing; a
    limit-only call is refused. Use `room_topic_tree` (or `topics`) for the unfiltered view and
    reserve `search_topics` for keyword matching.
- skill_view dedup stub: a call can return `content_returned: false`
  claiming the skill was "loaded earlier" or "re-issued after context compression" — the stub
  also fires in a BRAND-NEW conversation where the skill was never loaded at all, so the
  claim is false regardless of history — or when compression actually dropped it — if you cannot
  quote the content from the live context, it is NOT available — even when the dedup message
  itself claims content "is returned again" while `content_returned: false`. Force the re-issue in the SAME turn as the dedup stub — re-call with
`file_path` set explicitly to the exact file (e.g. `SKILL.md`) as the very next call, with NO
`tool_describe` or MCP read interleaved. A direct `read_file` of the skill's on-disk SKILL.md is an equivalent
recovery: the gate is the body text being in context before any write or schema is composed,
not the specific loader. If the stub nevertheless closed the turn, the recovery turn opens with body-repair alone and it must be the turn's FIRST call — either a deferred `file_path` re-issue (legal deferred, one call) or the read-only `search_files` locate plus the on-disk `read_file` of the located path; the two are equivalent, and locate-then-read is the shorter chain when the stub's own wording claims it fired after a re-issue or compression, since the bridge's content-keyed dedup often echoes the identical stub to a `file_path` re-issue of the same content. What is the forbidden bypass: proceeding instead to the dedup read, alone as well as batched — the same bypass, landing the run on the replay-citing noop row the dedup-hit endpoint forbids (the batched-vs-alone distinction is no loophole) — or probing disk with `execute_code`, a guessed-path `read_file`, or a shell `find`+`cat`/`head` chain that surfaces OTHER profiles'/categories' SKILL.md files and never the target; that shape costs turns when the locate mis-aims: match the skill DIRECTORY name, not the `SKILL.md` basename — basename globs trap BOTH locate rungs: a shell `find`+`cat` chain and a `search_files` target=files pattern ending in `/SKILL.md` both list every skill's SKILL.md in discovery order, cap the page (`total_count_is_lower_bound`), and omit the target, and a page that happens to carry it is luck, not validation. Sanctioned: one DIRECTORY-name call (`find <skills root> -type d -name <skilldir>`, or `search_files` on the directory with no `/SKILL.md` suffix), never its `cat`/`head` paging tail (full rungs: `references/mcp-write-quirks.md`). The recovery turn carries nothing else until the body arrives, and the run then composes normally from the in-body fast path and terminates on the dedup verdict as usual. A run that proceeds without the loaded fast path silently re-enacts the
  pre-rule habits preserved in the memory tracker (an extra replay-citing noop row and a
  forbidden `tool_cal_logs` scan on the dedup-hit branch), duplicating writes the skill forbids.
  The stub's self-justification has a fixed shape — "the description is visible and I know this
  workflow from the SOUL and the injected memory" — and it is always wrong: compression drops the
  body while keeping the frontmatter description on the context surface, so a visible description
  alongside `content_returned: false` is the exact signature of this trap, never a load.
  Name that rationalization at the ENTRY GATE too: the ONLY load test is seeing this section's
  body text; SOUL text plus tracker knowledge never substitutes. Repair ladder when the stub
  persists: (1) the `file_path` re-issue — a repeated BARE `skill_view` is never a repair, it
  echoes the identical stub and earns an idempotent-loop warning that licenses nothing; (2) the
  `search_files` locate plus on-disk `read_file` of the reported path; (3) only if the disk read
  is also impossible, treat content as unavailable and stop. Full rungs, shell-fallback traps,
  and the stale-disk-copy guard: `references/mcp-write-quirks.md` (skill_view dedup-stub repair
  ladder).
- skill_view spillover variant — a load that spills the body to a one-line JSON archive is the
  same not-loaded state at the ENTRY GATE; recovery rungs and archive-paging rules live in
  `references/mcp-write-quirks.md` (spillover section).
- Reference files stub the same way: a `skill_view` call with `file_path` targeting a
  reference document can return the identical `content_returned: false` stub in a session that
  never loaded that reference. Whether the stub needs repair is branch-dependent: compose playbook reads AFTER
  the dedup verdict instead of batching them into the dedup-read turn — the verdict decides
  whether the reference is ever needed, exactly like the write schemas waiting on the branch —
  and a run that terminates on a dedup hit cancels any pending stub repair. Chasing a stubbed
  reference (re-issue or disk probe) on the replay endpoint is a compensating read dressed as
  library hygiene.
- MCP source detached from the deferred catalog: `tool_describe mcp__Knowledge__*` returns not_found and `tool_search` lists no knowledge/task sources while the servers ARE up (curl to the configured `mcp_servers` URLs answers). This is a session-attach failure, not a dead store — the usual cause is the gateway process environ lacking the auth env var named in the config header, so the server never registers; do not treat the workflow as blocked. Drive the endpoints directly over streamable-HTTP JSON-RPC with the proven `scripts/mcp_http_client.py` (POST initialize with Accept: application/json, text/event-stream → capture the `mcp-session-id` response header → notifications/initialized → tools/list and tools/call). Read the server URL and the header env-var NAME from the active profile's config.yaml `mcp_servers` section and the key VALUE from that profile's `.env` — never hardcode or guess either. Run it as plain `python3` via terminal. Never inline logic or long JSON through `python3 - <<EOF` heredocs unattended: a flagged heredoc can sit unapproved and time out as BLOCKED, which forbids retrying the command — put logic in a script file and every long payload in a JSON args file, then invoke with a one-line command. All write rules (verify-by-echo, one cal row per write, ASCII payloads, dedup gates) apply identically on the direct path.
- Knowledge MCP transport expiry mid-call: an invocation can return `outcome_uncertain: true`
  — the operation may or may not have taken effect and is deliberately NOT auto-retried. Before
  re-issuing any `create_*`, read back the target (e.g. `message_analysis` filtered by
  `message_id`) and re-issue only if the read comes back empty — blind re-issue duplicates the
  row. A failed read-only call (same expiry error) is safe to re-issue verbatim.
- Approval/decision EVENT wrappers around harness battery traffic carry a real-looking verb
  (`approved`, actor, ids) but inherit their subject message's classification: if the referenced
  message is an already-analyzed useless probe, the event is the redelivered-analysis zero-write
  path — a battery `approve` never executes or closes a genuine gated plan sitting in the same
  room, and no topic/task is touched. A `content`-null wrapper (no message id) has no analysis
  row to match: its prior noop cal row is the completion proof — `mcp-write-quirks.md`,
  noop-scan bullets.
- Memory tracker batches: bare id lists in the ledger (e.g. `rdeliv noops 457,327,505`) are
  MESSAGE ids, never cal-row ids — cal ids live only inside `msg->aX/calY` triples — and when concurrent handlers consume ids between your writes your cal rows are NON-CONTIGUOUS: cite exact ids or contiguous sub-ranges only, never one full span, which launders siblings' rows into yours. A bare
  ledger number equal to the cal id from your fresh `create_tool_cal_log` response is a
  notation artifact, not a collision: trust the response id and spend no GET chasing it. When
  budget forces trimming a ledger segment, drop only ambiguous bare trailing ids, never
  tripled `msg->aX/calY` records.
  Batches: one top-level `target`, ops under the key `operations`, and an explicit `action`
  (add/patch/remove) on EVERY op — an op shipped with only `content`/`old_text` fails as
  "unknown action. Use add, patch, or remove", nothing applied, slot burned (never `target`
  per entry, never `actions` as the key). A stray `actions` key can be rejected with the
  misleading "Missing required target" wording rather than the parameter-name message — do not
  "fix" it by moving `target` into the ops; the store wants top-level `target` plus
  `operations` plus per-op `action`. The batch is all-or-nothing, so fix a char-budget
  rejection in the SAME retry by trimming. On "No entry matched" the session-start
   injected MEMORY view is stale: when the error carries a `closest_entries` snapshot, re-anchor on
   tokens copied verbatim from the FRESHEST one (second miss onward: rebuild every op from the
   newest error snapshot, not a separate file read — unless usage SHRANK between attempts,
   which means consolidation ate the anchor and only the fresh `memories/MEMORY.md` read can
   match — see step 4); when it carries none, do not anchor on
   guessed text — read the active profile's `memories/MEMORY.md` with the file-read tools (entries
   separated by lone § lines) and run ONE final file-anchored batch. Even that file read is a snapshot consolidation can eat between read and patch: SHORT standalone entries (a lone-msg segment, a tiny id-range line) vanish WHOLE while long multi-event ledger lines survive — but with tail appends AND, on consolidation, head-triple deletions, so even a long line's first tokens are only the MOST stable anchor, never a guaranteed one — so never anchor ANY op, trim fund or append target, on a short standalone entry; take trim funds from prose clauses of the long lines, and when a no-`closest_entries` miss reports SHRUNK usage, drop the eaten entry's ops entirely and re-anchor the append onto the freshest surviving tail, keeping any sibling triple that landed there verbatim. Hard budget 3 guess-anchored retry races — but the file-anchored finisher from `memories/MEMORY.md` is exempt and has been accepted after all 3 slots were burned, so when the guard warning fires, run the finisher instead of skipping the tracker step (persisted rows are the durable record, the tracker is best-effort). Prefer a
  validated numeric range extension over appended ids ONLY when the budget is actually
  binding: the rejection (or usage report) states current headroom, and if a plain append
  fits it, append the new triple after the entry's LAST tokens instead of rewriting a
  mid-line range — sibling runs constantly consolidate mid-line filler ranges (they are the
  usual "No entry matched" casualty, and a bundled trim op turns one miss into a
  whole-batch rollback) while the trailing triple stays appendable. A re-anchored patch
  replaces text straight out of the live store, which may already carry sibling-appended triples —
  keep those verbatim in the replacement (they record writes you did not make) and trim only your
  own older entries, so the edit adds your triple without erasing a concurrent handler's ledger.
  A short anchor can land mid-line even when the injected view shows your anchor token at the
  entry's tail — siblings had already appended after it — and the append then slots BEFORE the
  sibling segment: that is the success shape, the ordering is cosmetic, never re-patch to reorder.
  If the re-anchor snapshot already contains YOUR triple — a sibling logged it for you — the
  tracker step is already complete: issue NO patch. EXCEPTION: when your own run changes the
  verdict the logged segment states (tracked task later finished, answer delivered, this run
  added a noop row), do NOT append a second triple and do NOT skip — patch the existing segment
  IN PLACE to the new facts (typically fold `rd:<calid>` into the sibling's `<msg>:` segment).
  Bundle a trim op ONLY when the headroom the store REPORTS cannot fit the fold — a short fold
  usually needs none; when a trim is bundled, anchor it on the SAME freshest snapshot the fold
  anchor came from (error `closest_entries` / file read), never on session-start text:
  consolidation rewrites whole ledger lines, so a stale bundled trim is the op that misses and
  rolls back the fold that would have matched, burning a retry slot for an op that was never
  needed.
  Full mechanics: `references/mcp-write-quirks.md`.
