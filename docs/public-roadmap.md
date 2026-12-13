# cliany-site Public Roadmap

- **Updated:** 2026-12-13
- **Current baseline:** v0.16.400 release preparation (`v0.16.398..HEAD`, rolling up the unpublished v0.16.399 candidate).
- **Verified publication:** v0.16.398 ([three-channel and actual PyPI acceptance](https://github.com/pearjelly/cliany.site/pull/126#issuecomment-6815068430)).
- **Earlier publications:** [v0.16.397](https://github.com/pearjelly/cliany.site/pull/125#issuecomment-6813013687) and [v0.16.396](https://github.com/pearjelly/cliany.site/pull/121#issuecomment-6811949279).
- **Previously published baseline, October 17:** v0.16.390 ([distribution verified; fresh-generation acceptance failed](https://github.com/pearjelly/cliany.site/pull/101#issuecomment-6224129791))
- **Maintainer roadmap:** [roadmap-2026-q3.md](roadmap-2026-q3.md)
- **October value plan:** [2026-10-02-october-value-plan.md](plans/2026-10-02-october-value-plan.md)

cliany-site turns real browser workflows into reusable CLI commands. The Q3 roadmap below records earlier work; the October plan prioritizes verified first use and reliable real workflows.

## December 13 Release Preparation

The planned `v0.16.399` candidate is skipped as a standalone tag and rolled into [v0.16.400](releases/v0.16.400-draft.md) from `v0.16.398..HEAD`, together with `02b9e5fd`, PR `#142`, PR `#143`, PR `#122`, and the `#147` doctor documentation update (current JSON envelope and external Chrome WSS connectivity checks with `CLIANY_CDP_TIMEOUT`). Issues `#141` and `#131` stay open until post-release verification on published `v0.16.400`; `browser-use` 1.x migration will be handled in a dedicated follow-up effort.

## November 12 Current Priorities

Published v0.16.398 rechecks temporarily duplicate named inputs after document initialization and refuses consecutive clicks on the same observed cross-page link before dispatch. The accepted candidate, final master and actual PyPI install each passed 3/3 real workflows and 9/9 returned-row checks separately. The [original duplicate-click failure](user-evidence/2026-11-12-duplicate-navigation-plan.md) and later provider failures remain recorded. [Issue #124](https://github.com/pearjelly/cliany.site/issues/124) remains open: the controlled input correction does not establish the cause of the intermittent public failures.

The [v0.16.399 candidate](releases/v0.16.399-draft.md) combines two first-use fixes. [PR #129](https://github.com/pearjelly/cliany.site/pull/129) blocks malformed model replies during strict preflight; [PR #127](https://github.com/pearjelly/cliany.site/pull/127) retains the final attempt's sanitized reason for JSON-only callers. The two draft receipts are separate evidence. Revalidate the exact combined candidate and final master before publishing.

The [v0.16.400 integration candidate](releases/v0.16.400-draft.md) combines [grounded lists, explicit zero and bounded output](https://github.com/pearjelly/cliany.site/pull/134#issuecomment-6817333134) with [pre-install compatibility checks](https://github.com/pearjelly/cliany.site/pull/135#issuecomment-6817535082). Keep the separate v0.16.399 release unchanged. Revalidate the combined build with both Python Docs and crates.io, then verify the public CLI and pinned archive before any case promotion. Local results are not public availability or independent first use.

The follow-up candidate also distinguishes a still-initializing page from a missing named field. The [Chromium comparison](user-evidence/2026-11-12-missing-input-readiness.md) preserves the earlier Python Docs failure separately; it is not a root-cause claim.

The same candidate surfaces [live recovery guidance](user-evidence/2026-11-12-doctor-live-recovery-hint.md) and stops copying the configured address into [doctor diagnostics](user-evidence/2026-11-12-doctor-endpoint-privacy.md). Keep the original provider failures separate and require a fresh live preflight before any further generation.

Separate source follow-ups address [late result-list observations](user-evidence/2026-11-12-late-submit-extract-observation.md) and [clicks planned from the previous document](user-evidence/2026-11-12-unobserved-navigation-followup.md). The latter preserves Issue #141's distinct failure in the 2/3 Python Docs cohort. Validate the exact follow-up with fresh real exploration and returned-row comparisons before integrating; neither follow-up changes the separate v0.16.399 release.

Independent first use is still 0/2 on fixed [0.16.387](first-use-trial.md). Keep A/B, first attempts, help and retries separate, and exclude maintainer tests. November 12 reached three formal Shanghai publications; do not publish another today or promote a case on these results.

## October 28 Disconnect Prepublication History

Published395 completed exact-source/master, official-package and three-end gates. A separate [native controlled teardown cancellation](user-evidence/2026-10-28-chrome-disconnect-cleanup.md) on actual395 left its owned Chrome and port alive. Source396 always runs bounded ownership cleanup after session teardown; real cancellation must propagate, while an external reused browser survives. This is a new stage-specific failure, not a diagnosis of historical Issue116. Initial erroneous TimeoutError assertions are retained separately: it is an already-handled OSError subclass. Require new complete source/master/package/real-workflow/CI/tagged/publication gates. The fresh online check observed2/3 formal publications today; recheck before any tag. Independent first use remains0/2 on fixed387, A/B, first failures, help and retries separate. No quota-only release or candidate promotion.

## October 28 Startup Prepublication History

Published394 completed full source/master, official-package and three-end gates. A new [actual394 cancellation control](user-evidence/2026-10-28-chrome-startup-cancellation.md) returned exit130 while its owned Chrome remained alive. Source395 cleans failed startup and delivers pending async cancellation before ownership handoff. The first cleanup prototype still failed native checks; preserve those results and require new exact-source/master/real-model/package/CI/tagged/publication gates. No timing/model budget increase, existing-browser shutdown or historical timeout-cause claim. Independent first use remains0/2 on fixed387, A/B, first failures, help and retries separate. Today1/3 formal publications; no quota-only release.

## October 27 Prepublication History

Published393 remains the verified distribution. Source394 addresses the [reproduced occupied-port discovery failure](user-evidence/2026-10-27-local-cdp-discovery.md): malformed local JSON no longer produces a generic exception, and a non-CDP listener is not automatically replaced with a new Chrome launch. Exact-source, final-master, real-workflow, package, CI, online release-capacity and publication gates remain separate. It does not resolve the intermittent startup timeout or authenticate an endpoint.

During Click command execution, source394 also reports cancellation as `E_CANCELLED`; a direct keyboard interrupt exits 130, while existing generated wrappers preserve the error and retain outer exit 1. [Issue116](https://github.com/pearjelly/cliany.site/issues/116) keeps the original browser failure, a signal control reproducing the empty error, and a later timed-out post-change control with unknown signal delivery. No result rescoring or root-cause claim.

The fixed387 maintainer first-use attempt failed during adapter download; a later retry succeeded. Preserve both observations, not a new first-use success rate. Two independent non-builders are still needed on the fixed [trial](first-use-trial.md); first attempts, assistance and retries remain separate, and A does not count as browser B. No candidate promotion or alpha claim.

## October 22 Current Priorities

The393 source addresses [Issue113's captured actor-backend wait failure](user-evidence/2026-10-22-browser-wait-backend.md), not a cadence-only version. Keep official392's six native failures, the expanded prototype failures and source controls separate; repeat all exact-source/final-master, real-provider, package, CI, tagged, online-capacity and publication gates before claiming official393. Candidate access checks stopped before doctor/model work; no site is promoted. The392 publication/capacity statements below are captured prior receipts, not a claim that newer sources are published or a current online quota result.

Published392 addresses the [captured failed-plan recording gap](user-evidence/2026-10-22-rejected-plan-recordings.md). Its [final receipt](https://github.com/pearjelly/cliany.site/pull/110#issuecomment-6333140966) verifies exact-source/final-master gates, all4,000 actual test IDs (3,909 local non-embodied+91 remote browser, no missing/overlap), matching GitHub/PyPI artifacts, correct production pages/aliases and final remote distribution audit. A separate actual PyPI392 default-recording cohort passed3/3 real generations and9/9 all-returned-row comparisons;12 installed-package Chromium controls and30 CLI/SDK/HTTP comparisons passed. Private failure journals are not execution receipts. Original failed cohorts, initial post-publication TLS/EOF failures and partial download remain preserved; these passes do not reconstruct old missing evidence or establish independent first use.

Earlier published391 completed exact-source/final-master gates, matching GitHub/PyPI artifacts, correct production homepage/docs/aliases and the final remote distribution audit. The [receipt](https://github.com/pearjelly/cliany.site/pull/109#issuecomment-6332109657) distinguishes3,900 local non-embodied and89 remote browser tests (all3,989 IDs, no missing/overlap) and separate source/master/public-package cohorts. Actual PyPI391 passed3/3 generations and9/9 returned-row checks. Capped100-row prefixes are not complete collections or general reliability; earlier failed cohorts remain failed.

The October22 post392 feedback check found only maintainer comments on33/55 and no First Use report titles. Independent first use remains0/2. The user needs to invite two non-builders using the unchanged fixed published387 [trial](first-use-trial.md), preferably with one trying browser path B. Require at least one unaided install-to-result success and separate normal-page comparison. Preserve first failures, help timing and retries; API path A does not satisfy browser acceptance. Do not silently repin trials or count maintainers as participants.

Today has two verified releases,391 and392 (fresh actual-publication count2/3 at this check). Prioritize first-attempt feedback, reproduce its most common blocker, then fix it with a failure regression. The [bounded installed-package issue audit](user-evidence/2026-10-22-post392-issue-acceptance.md) adds11 native and142 contract controls without new model discovery or a version bump; unresolved reliability/latency evidence stays open. Do not repeatedly revalidate old391/392 candidates or create a quota-only third version. No alpha claim or case promotion follows from publication.

## October 22 Prepublication History

The following earlier candidates/blockers are dated history, not current distribution instructions. The publication receipt above does not rescore them.

The latest candidate's [captured failed value action](user-evidence/2026-10-22-failed-value-actions.md) leaves1/3 workflows successful:3 planned replays passed,3 failed,3 did not run. Reject observed non-editable-link value actions before recording, stop on actual step failure, and statically refuse the known invalid legacy step. Native red/green and120 focused checks do not replace fresh complete source/master/package/live gates;391 remains unpublished and independent first use stays0/2.

PR103 merged after its scoped green gates, but the [new final-master ordinary study](user-evidence/2026-10-22-observed-extract-prerequisites.md) failed2/3 workflows (6/9 planned checks passed,3 not run). No391 tag/publication followed. A follow-up uses the same one repair to advance only observed prerequisites and adds only ordinary-CI manual dispatch for missing final-SHA automatic runs. Controlled72 tests/4 native cases are not fresh acceptance; repeat all new source/master/official-package gates.

Fresh actual-wheel ordinary acceptance failed2/3 workflows (6/9 planned checks passed,3 not run). The [new evidence](user-evidence/2026-10-22-planning-observation-and-extraction.md) separates captured blank AX/model-guessed navigation from the unrecorded older selector cause. A bounded correction consumes existing steps on blank observations and preflights mixed extraction plans with the same shared repair. Unit/native red/green precedes new full/exact-head CI/live gates; retain all failed cohorts.

Revalidate the current391 candidate rather than reusing October18 CI or quota. The extra manual visual-feedback blocker introduced on October18 was not part of the project release checklist and is withdrawn. Candidate manual preview remains unperformed after tool denial; do not route around it or count automated checks as manual approval. Record residual visual risk in release notes, retain required production homepage/docs/alias checks, and require fresh exact-source/master, package, CI, tagged and online-capacity gates. Independent first use stays0/2 on fixed published387.

## October 18 Source Finalization History

The meaningful391 corrections have an [October17 exact-head/local-wheel receipt](https://github.com/pearjelly/cliany.site/issues/107#issuecomment-6227361707):3,933 unique local/remote test IDs,30/30 controlled CLI/SDK/HTTP comparisons and a separate real3/3 generation/9/9 replay study. Original failures have a [persistent private archival receipt](https://github.com/pearjelly/cliany.site/issues/107#issuecomment-6227442566), not public raw logs. October18's initial actual online formal-release count was0/3 and clean-source strict target readiness passed. These snapshots do not waive fresh finalized-source, final-master, tagged, three-end or official-package gates. New source copy no longer carries a current unpublished/cap-full banner; it is not itself proof of publication. Independent reports remain0/2 on fixed published387, with no case promotion.

## October 17 Preparation History

**Captured alias failure:** [Issue107 evidence](user-evidence/2026-10-17-generated-parameter-aliases.md) retains4 wrong-success SDK/HTTP comparisons on the previous391 local wheel, despite58f41331's scoped green CI and real study. Match CLI's existing internal parameter aliases; public accepted keys and static refusal stay unchanged. The latera10571d6 receipt above is separate; October17 had no fourth publication or independent-user credit.

The [v0.16.391 draft](releases/v0.16.391-draft.md) prepares the meaningful successor without releasing a fourth October17 version. Pre-version9d0d0c0f passed3,902 full offline tests, exact-head ordinary/Chromium CI, an ordinary real3/3 generation/9/9 replay study, and a separate explicit fixed-baseline1/1 generation/3/3 diagnostic. [The completed source receipt](https://github.com/pearjelly/cliany.site/issues/106#issuecomment-6226689026) does not substitute for new versioned/local-wheel and final-master/publication gates. Existing adapters/archives and all failed reports stay unchanged; independent reports0/2 and fixed human trial0.16.387 remain separate. Finalize actual date and public copy only when fresh online capacity and all required gates permit publication.
Prior3835349d source passed3,850 full tests, exact-head ordinary/Chromium CI and a separate uninstrumented3/3 generation,9/9 row study. A new [staged-workflow review](user-evidence/2026-10-17-recorded-workflow-fidelity.md), Issue106, nevertheless reproduces seven controlled wrong successes: replay cleanup deletes necessary repeated stages and scalar parameter binding alters a fixed baseline. The unpublished correction preserves recorded multiplicity and explicit input ownership, with an explicit multi-index form rather than target/default guessing. Native CLI/SDK/HTTP red/green is not fresh-model or independent-user acceptance; new full/CI/live gates remain required. Today remains3/3 releases, independent reports0/2, no old adapter patch or case promotion.

The prior bb source passed3,827 full tests and exact-head ordinary/Chromium CI, yet its separate diagnostic remains failed at1/3 workflows:3/9 planned checks passed,3 failed and3 did not run. [Issue105 evidence](user-evidence/2026-10-17-collection-input-scope.md) retains fixed-query results mixed with later parameterized output and a separate ungrounded extraction. The subsequent unpublished correction freezes probe/business/baseline purpose before execution, preserves full histories and refuses unmarked reads before any real parameter effect. Native red/green is controlled, not fresh-model acceptance; its later3835349d source gates above do not rescore the old failure. Independent reports0/2 and October17 capacity3/3 remain separate.

The prior79ce9402 source passed full3807 and a separate uninstrumented real3/3 workflow,9/9 row study, without replacing any earlier failure. A new [adversarial parameter-effects review](user-evidence/2026-10-17-parameter-binding-effects.md) found name-only repair and later-argument clobber bypasses. The unpublished correction validates the whole binding set after overrides, preserving valid placeholders/atom mappings and the existing shared repair budget. Native old-source red/new-source green and offline controls precede new complete gates; no fourth October17 release or independent-user credit follows.

The [new captured candidate-presentation diagnostic](user-evidence/2026-10-17-extract-candidate-presentation.md) shows an observed class-only list offered despite tied semantic identity, alongside a usable anchored candidate. The unpublished correction filters only extraction choices through current semantic grounding/unique resolution; action refs and runtime refusal remain unchanged. Native red/green does not establish real acceptance. Preserve the prior d33b9dae ordinary study at1/3 workflows (only3/9 planned replays executed/passed), the diagnostic's separate recorder collisions and all older scores. No fourth October17 publication or independent-user credit follows.

Unpublished PR103 source passed 3,774 full tests and exact-head ordinary/native CI, but the real study still passed only **2/3 workflows, 7/9 replays**. A declared query was assigned to navigation value while its actual URL stayed fixed. [Issue 104 evidence](user-evidence/2026-10-17-parameter-binding-execution.md) retains that failure and native red/green; the next correction refuses non-executable bindings before execution and shares the existing single semantic-plan repair. A new combined-source real study and complete gates are still required. No independent-user credit or fourth October17 release follows.

Published v0.16.390 completed 3,739 final-master tests, exact-SHA ordinary/native CI, matching GitHub/PyPI bytes, correct production and strict remote distribution audit. Its separate official fresh-generation study passed only **2/3 workflows and 6/9 returned-value checks**, despite nine successful CLI statuses. One generated command emits two identical collection outputs. [Issue 102](https://github.com/pearjelly/cliany.site/issues/102) and the [dated evidence](user-evidence/2026-10-17-duplicate-terminal-collections.md) retain the failure, a native six-rows-versus-three reproduction and an unpublished bounded-planning correction. Focused source tests do not complete real-model or publication acceptance. Today is already 3/3 formal releases; do not publish another tag. Independent reports remain 0/2 on fixed 0.16.387, with no case promotion.

Published [v0.16.389 diagnostics](user-evidence/2026-10-17-remote-install-diagnostics.md) completed 3,698 final-master tests, exact-SHA ordinary/Chromium CI, matching GitHub/PyPI bytes, correct production and strict remote audit. It preserves safe remote-install categories and useful repair hints, omitting URL login credentials and upstream bodies. Real controlled HTTPS failures and preserved public download failures stay separate; timeout/retry, hash and TLS policy are unchanged. The independent trial stays pinned to published 0.16.387; reports remain 0/2.

The pre-v390 [semantic readiness work](user-evidence/2026-10-17-semantic-workflow-readiness.md) followed a fresh official-package public study with only 1/3 complete workflows, despite 9/9 controlled trials. Delayed native controls reproduced missing named fields and result regions; the correction waits for semantic observations without repeating input/submission. Original failed-turn causes are not reconstructed from later passing observations. Its subsequent source checks and distribution receipt do not override the official duplicate-collection failure above.

The first fixed-source study still passed only 1/3 complete workflows (7/9 replays). Subsequent read-only event-boundary diagnostics captured successful typing before DOMContentLoaded, followed by an empty submitted query. A controlled native reproduction confirms initialization can reset the field. Named input observes initialization and refreshes semantic refs within the existing budget, without waiting for slow images or repeating actions. At that stage the draft was not ready; missing collection guards stay intact and earlier untraced failures are not retrospectively assigned this cause.

The separate new clean-source study then passed strict real capability doctor, three fresh generations and all nine changed-query row comparisons, with unchanged generated core. Six positive outputs remain 100-row prefixes and three valid zero matches agree with a normal-page empty list. Pre-version source passed 3,734 offline tests and exact-head ordinary/native CI. Those source results led to v0.16.390 preparation, not retrospective rescoring or independent-user credit; the later official study remains separately failed above.

Published v0.16.388 completed [final-master, three-end and official installed-package acceptance](https://github.com/pearjelly/cliany.site/pull/98#issuecomment-6220439464): 3,650 full tests, exact-SHA ordinary/Chromium CI, matching GitHub/PyPI bytes, correct production and strict remote distribution audit. Its [budget correction](user-evidence/2026-10-17-list-settle-budget.md) includes awaited CDP probes in the existing ten-second readiness budget and fixes a captured missing-body failure. Initial source/official-package download failures remain failed; separate rechecks are not independent users or a continuing availability guarantee.

A new captured public replay failure identified a null document body in the readiness probe. Missing scope now stays loading within the same budget, with native checks for later body restoration and permanent absence; earlier failures remain recorded, not rescored.

Published v0.16.387 completed [final-master, three-end and official installed-package acceptance](https://github.com/pearjelly/cliany.site/pull/97#issuecomment-6188983342): 3,622 tests and exact-SHA ordinary/Chromium CI, matching GitHub/PyPI bytes, correct production deployment and strict final distribution audit passed. The [row-integrity review](user-evidence/2026-10-14-demo-row-integrity.md) retains six wrong successes on v0.16.386 and all source gate failures. Jenkins timeouts/503 and the first official browser list_unsettled failure remain failed observations; later recovery and a separate capped browser recheck are not rescored first attempts or independent users. Nonblank fields do not prove factual correctness or URL safety.

Published v0.16.386 completed [final-master, three-end and installed-package acceptance](https://github.com/pearjelly/cliany.site/pull/95#issuecomment-6159679381): 3,526 offline tests, exact-SHA ordinary/Chromium CI, matching GitHub/PyPI, production aliases and fresh public-package API/browser/fault checks passed. Its [child diagnostic correction](user-evidence/2026-10-14-demo-step-failures.md), fixed-version guide and failure-first form do not complete independent-user acceptance. Earlier invitation versions and original failures stay historical evidence.

Published v0.16.385 completed [final-master and three-end installed-package acceptance](https://github.com/pearjelly/cliany.site/pull/92#issuecomment-6121504202): 3,510 offline tests, exact-SHA ordinary/Chromium CI, three fresh public-package generations and nine changed-query independent-browser checks passed. This does not replace the independent first-user gap below.

Published v0.16.380 completed [fresh installed-package semantic replay acceptance](https://github.com/pearjelly/cliany.site/issues/37#issuecomment-6076273211) and [three-end publication](https://github.com/pearjelly/cliany.site/pull/81#issuecomment-6076272643). Three fresh public-package explorations and six changed-layout output/independent-browser checks passed; Issue 37 is closed for the native semantic scope only. The retained source studies and 273.46-second public wait are not general reliability, latency, complete-collection or independent first-use evidence.

Published v0.16.381 stops rejected model HTTP requests without retries caused by gateway-body keywords, preserves CLI/live doctor authentication failures and adds safe attempt-error diagnostics. Final-master 3,363 tests, ordinary/Chromium CI, matching GitHub/PyPI assets, production inspection and fresh installed-package checks passed. The [review](user-evidence/2026-10-10-safe-llm-retries.md) retains a failed real preflight with no matrix trials started; Issue 38 stays open.

Published v0.16.382 includes the [SDK/HTTP first-generation correction](user-evidence/2026-10-10-sdk-first-generation.md) and [typed provider-error boundary](user-evidence/2026-10-10-sdk-provider-errors.md). Final master passed 3,413 offline tests and ordinary/Chromium CI; GitHub/PyPI hashes, production aliases and final distribution audit passed. Fresh public-package strict real doctor, one SDK generation, six capped/empty SDK/HTTP replays and six controlled model-error checks passed. Issue 84 is closed for its typed-failure boundary. This is not full response parity, general provider availability or independent-user evidence; [the receipt](https://github.com/pearjelly/cliany.site/pull/86#issuecomment-6095641288) retains the scope and earlier warnings/failures.

Published v0.16.383 completed [three-end and installed-package acceptance](https://github.com/pearjelly/cliany.site/pull/88#issuecomment-6096183398) for [parameter integrity](user-evidence/2026-10-10-sdk-parameter-integrity.md). Final-master 3,462 tests and ordinary/Chromium CI passed; fresh public-package checks rejected 16 misspelled inputs before browser work and retained correct capped-prefix replays. Issue 87 is closed only for this scope. Maintainer checks are not independent first use or complete collection.

Published v0.16.384 completed [browser-acquisition three-end and installed-package acceptance](https://github.com/pearjelly/cliany.site/pull/90#issuecomment-6118610345). Final master passed 3,500 tests and ordinary/Chromium CI; fresh official-package checks covered five actual unavailable-endpoint SDK operations, two HTTP JSON 503 routes and two real browser/encrypted-cookie groups. Issue 89 is closed for that scope only; the recovery probe transition was scripted and no case was promoted.

The [v0.16.385 semantic-planning review](user-evidence/2026-10-12-semantic-plan-review.md) retains the earlier 2/3 source study and unrecoverable failed-turn selector. An inspectable follow-up selected an observed class-only list without unique semantic identity. Before execution/recording, extract-only turns with current read-only AX candidates now share the interactive gate's one bounded correction. Native browser recovery and 3,510 source tests pass; a declared fresh study passed 3/3 generations and 9/9 changed-query/independent-browser checks. Capped maintainer results are not independent first use, case promotion or published-package acceptance; versioned/final-master and three-end publication gates remain separate.

Published v0.16.379 completed [first-generation installed-package acceptance](https://github.com/pearjelly/cliany.site/issues/77#issuecomment-6074014750). The [returned-value review](user-evidence/2026-10-09-returned-value-and-first-generation-review.md) records the stronger `per-row-v2` oracle and capped public-site prefixes. Historical scores cannot be rescored; correct prefixes are not complete collection. The [alpha audit](plans/2026-10-04-alpha-readiness-audit.md) still concludes not ready, and independent first use and the browser case remain open.

The v0.16.376 runtime isolation change lets first-use trials select `CLIANY_RUNTIME_HOME` without replacing Chrome's OS HOME. Demo subprocesses and persisted runtime artifacts now share that directory. A [maintainer's public Jira check](user-evidence/2026-10-08-runtime-home-isolation.md) installed the pinned adapter, returned five real issues and reused the installation; independent first-user acceptance remains open.

The v0.16.377 OpenAI-compatible client policy sets a 120-second network-operation timeout and removes SDK-internal retries while preserving visible exploration retries. The [current integration review](user-evidence/2026-10-08-request-budget-integration.md) passed 9/9 controlled trials, 12 checked replays and one public documentation workflow; it also retains two failed preflight-only starts and the prior 29/30 full study. Network timeouts are not end-to-end deadlines, and these samples do not establish a general latency improvement or independent first-user success.

September 28 navigation follow-up: a real crates.io attempt reached browser navigation timeouts, while a direct request from the maintainer network returned HTTP 403. `explore` now identifies both the browser's 20-second `Page.navigate()` timeout and the event bus's 30-second navigation-handler timeout as page-readiness failures, with no claim that a model or generated adapter succeeded. The crates.io case remains a candidate until its normal search page can be reached and the read-only workflow can be verified.

The [npm access check](user-evidence/2026-09-28-npm-access.md) found a Cloudflare verification page, not package results. The next-version Chrome navigation check now reports that observed page as `E_PAGE_NOT_READY` rather than a successful workflow, including a partially loaded challenge tree. npm remains a candidate; normal site access and an independently verified read-only result are still required.

Next-version local validation: with a separately opened CDP browser, a real model generated one command that replayed a small form workflow and returned two different requested results. The [evidence](user-evidence/2026-09-28-live-local-explore.md) also records an earlier broken split command. Temporary system HOME was a confound in navigation-timeout tests: two auto-launched Chrome runs with normal system HOME and isolated runtime data reached the local page. This candidate work is not yet published and does not validate PyPI, npm, crates.io, or Jev live accuracy.

The [generated-browser lifetime follow-up](user-evidence/2026-09-28-generated-browser-lifetime.md) found a separate replay defect: nested steps closed an auto-launched Chrome after navigation, leaving the next step on a new blank page. The next-version candidate keeps that browser for the full command. An unchanged published PyPI adapter then reached its search click before the observed `Client Challenge` blocked extraction; a local generated workflow replayed two distinct form results on auto-launched headless Chrome. This is not a successful PyPI online smoke.

September 28 release candidate: the PyPI search adapter is a published GitHub Release asset with a verified SHA-256. Installation and strict verification from the public HTTPS URL passed in fresh HOME directories. The read-only search still meets PyPI's `Client Challenge`, so the case remains a candidate until a normal online result is independently verified. The newly configured OpenAI-compatible provider passed a live preflight; Jev's live accuracy remains unmeasured.

September 23 follow-up: v0.16.358 made live-provider transport failures actionable in JSON and documented Jev's explicit consent and read-only boundary on the public site. The active Jira demo passed strict verification and returned five read-only issue rows. The v0.16.360 first-result command now packages that install, verification, and read-only query into one guarded CLI flow. A [fresh-HOME run on September 28](user-evidence/2026-09-28-jira-demo.md) repeated that result with published v0.16.363 and reused the adapter on a second run; it reads Jira's public API, not a browser workflow.

September 22 audit: Jenkins is degraded because its published archive lacks required v3 metadata. Confluence is also degraded: its historical adapter uses a title filter, while the advertised keyword query returns zero rows. Two active cases remain. Jira returned five issues. Package installation and dry-run reject invalid v3 metadata before replacing existing adapters; configured evidence row checks now reject empty demo results. See the [original audit](user-evidence/2026-09-22-active-demo-audit.md) and [Confluence follow-up](user-evidence/2026-09-22-confluence-keyword-audit.md).

## What Is Already In Place

In v0.16.357, real saved adapters pass a local Chromium form test through CLI, SDK, HTTP, workflow, and serial batch. Two changed inputs return Ada and Grace, explicit browser selection leaves a separate default browser untouched, and recorded names/roles recover from invalid saved refs. Standalone click/type use the supported event API. Jev adds opt-in, read-only intent lookup; its live model quality is not yet validated.

Workflow/batch now preserve returned data, support indexed references, reject invalid conditions, propagate root execution options, and fail nonzero with one JSON error object. Child stderr no longer corrupts JSON, invalid results cannot become successes, and allowing zero matches does not waive missing-field errors.

A deterministic-model exploration test now covers real browser observation/actions, result construction, adapter generation, persistence, and fresh CLI replay with changed inputs. It exposed and repaired missing source URLs caused by an outdated page metadata API. This is offline model-boundary integration, not evidence that a live model can discover a new public workflow.

The shared executor's browser routing and non-mutating dry-run repair shipped in v0.16.356. v0.16.357 adds Cookie restoration before navigation, refusal of equal-score or conflicting semantic targets, and safe serial batch execution. These tests do not establish full cross-entrypoint parity, localStorage restoration, arbitrary duplicate-name disambiguation, browser concurrency, or live public-site generation. See the [acceptance plan](plans/2026-09-22-reliability-acceptance.md) and [v0.16.357 release handoff](releases/v0.16.357-draft.md).

- A 10-minute first-run path that starts with `doctor`, real demo cases, and replay before requiring users to configure an LLM.
- A real case catalog with CRM, DevOps, knowledge-base, and package-search workflows.
- Structured JSON envelopes for success and failure, including retryable LLM outage reporting through `E_LLM_UNAVAILABLE`.
- Adapter verification, marketplace packaging, metadata validation, and generated-code security checks.
- Four maintained historical demos with copyable GitHub Release asset URLs and pinned SHA-256 installation checks.
- Release readiness and publication checks that keep GitHub Release, PyPI, CI, changelog, website publication, and case catalog validation tied together.

As of v0.16.356, synchronous Python callers can use `save_session(domain, cdp_url=..., headless=...)` without managing an event loop. It delegates to the same validated `ClanySite.save_session()` path, preserving the session-host boundary and browser configuration rather than bypassing Chrome or persistence safeguards.

## Near Term: 2026-07-29 to 2026-08-05

The next focus is turning candidate real-world cases into verified active demos.

The published v0.16.365 Confluence package passed an independent pinned-hash install, strict verification and read-only replay. The maintained search case can now be active; the historical exact-title package remains unsuitable, and existing user adapters are not replaced automatically. See the [public package audit](user-evidence/2026-10-01-confluence-public-package-audit.md).

The published v0.16.367 Jenkins job-list package passed an independent pinned-hash public-asset install, strict verification, and read-only replay with the PyPI CLI. It returned five of 106 top-level entries, so the maintained case can now be active; the historical v0.14.1 archive remains unsuitable. See the [public package audit](user-evidence/2026-10-02-jenkins-public-package-audit.md).

As of v0.16.329, public candidate issue rewrites protect attached Doctor Preflight Evidence: an explicit `--apply --confirm-rewrite` without the current `--doctor-json` now stops with `doctor_json_required_before_rewrite` instead of erasing a traceable values hash. The default audit remains read-only, and the guarded rewrite path still requires current evidence.

As of v0.16.330, a GitHub API or network transport failure during the candidate issue audit is reported as retryable `E_GITHUB_UNAVAILABLE`; the audit does not synthesize `missing` issue states or permit an apply path until remote issue state can be read.

As of v0.16.331, a genuinely `missing` candidate issue carries an exact `issue_template_command` and a manual-review next action in JSON and human output. The audit remains read-only and never creates a public issue, so maintainers can move from detection to a reviewable handoff without mistaking automation for authorization.

As of v0.16.332, a GitHub GraphQL `EOF` transport failure is also reported as retryable `E_GITHUB_UNAVAILABLE`, keeping the no-false-`missing` boundary intact when the CLI loses the API connection before issue state is returned.

As of v0.16.333, explicit GitHub HTTP 500/502/503/504 failures during candidate issue reads are also reported as retryable `E_GITHUB_UNAVAILABLE`; the audit never synthesizes missing state or permits `--apply` before remote issue state is readable.

As of v0.16.334, GitHub rate-limit responses, including HTTP 429, rate-limit 403 messages, and secondary rate limits, are also reported as retryable `E_GITHUB_UNAVAILABLE`; ordinary permission failures remain distinct and the audit stays read-only until remote state is readable.

As of v0.16.335, when a GitHub rate-limit response includes `Retry-After` or a reset timestamp, the read-only audit preserves that retry hint in the structured error so maintainers know when to retry without changing the missing/`--apply` boundary.

As of v0.16.336, ordinary `doctor --json` returns an existing stable error code, such as `E_CDP_UNAVAILABLE`, for a hard Chrome/CDP environment blocker instead of collapsing it into `E_UNKNOWN`; the complete `checks` and `summary` remain in `error.details` for repair guidance and automation.

As of v0.16.337, strict release readiness checks that both roadmap views declare the package's exact version before a tag can be created. This keeps contributor-facing plans and the published package aligned; it does not establish browser, LLM, candidate adapter, or third-party workflow readiness.

As of v0.16.338, Python SDK `doctor()` and HTTP `GET /doctor` reuse the CLI's structured checks, summary, and stable hard-blocker diagnostics. Default calls remain local-only; an explicit live preflight and requested capability follow the existing provider gate, so this does not establish live LLM, candidate adapter, browser, or third-party workflow readiness.

As of v0.16.339, newly generated adapter commands make root `--sandbox` effective before any atom command starts. SDK `execute(..., sandbox=True)` and HTTP `POST /execute` use the same parameter-resolved local policy, returning `E_SANDBOX_VIOLATION` / `422` for a rejected action before Chrome starts. This does not establish Chrome, LLM, candidate adapter, or third-party workflow readiness.

As of v0.16.340, strict publication audit retries two short-lived Git remote or GitHub/PyPI JSON transport failures before declaring a blocker. A persistent remote failure or any HTTP response remains blocking evidence, so this improves maintainer recovery without treating unavailable public artifacts as published.

As of v0.16.341, the public site and documentation use explicit local system font stacks instead of requesting Google Fonts at runtime. This removes a third-party font request from the first visit; it does not establish browser, LLM, candidate adapter, or third-party workflow readiness.

As of v0.16.342, `GET /adapters?detail=` shares the API's strict boolean parsing with `GET /doctor?llm_live=`. Valid `true`/`false`, `1`/`0`, and `yes`/`no` spellings remain compatible; an invalid value returns `BAD_REQUEST` / HTTP `400` instead of silently falling back to the compact adapter list.

As of v0.16.343, each of those boolean query keys may occur at most once. Repeated keys, including conflicting pairs such as `?detail=true&detail=false`, return `BAD_REQUEST` / HTTP `400` rather than leaving a client dependent on query-string ordering.

As of v0.16.344, `GET /doctor` rejects repeated `require_capability` keys and `GET /verify` rejects repeated `domain` keys with `BAD_REQUEST` / HTTP `400`. A request can no longer silently choose a capability or adapter domain based on query-string ordering.

As of v0.16.345, the required text fields for `POST /explore`, `POST /execute`, and `POST /login` are explicit non-empty strings. Malformed JSON stops at the HTTP boundary with `BAD_REQUEST` / HTTP `400` instead of reaching browser or SDK work; this does not establish Chrome, LLM, candidate adapter, or third-party workflow readiness.

As of v0.16.346, HTTP write endpoints reject unknown JSON fields with `BAD_REQUEST` / HTTP `400` rather than silently dropping a misspelled client parameter. `POST /explore` still accepts the documented `workflow_description` compatibility alias.

As of v0.16.347, `POST /explore` and `POST /login` accept only whitespace-free `http` or `https` URLs with a host. Unsupported schemes, hostless URLs, malformed ports, and whitespace-containing values return `BAD_REQUEST` / HTTP `400` before SDK or browser work begins; `POST /execute` is unchanged.

As of v0.16.348, direct `ClanySite.explore()` and `ClanySite.login()` calls use that same URL boundary. Unsupported schemes, hostless URLs, malformed ports, whitespace-containing strings, and non-string values return `INVALID_URL` before an explorer or browser session is constructed.

As of v0.16.349, direct SDK `doctor()` requires a real boolean `llm_live` and a string capability. Invalid values return `E_INVALID_PARAM` before a CDP connection or live provider preflight, so a truthy value such as `"false"` cannot accidentally trigger a provider request.

As of v0.16.350, direct SDK `explore()` requires a non-blank text workflow and `navigate()` accepts only whitespace-free HTTP(S) URLs with a host. Invalid input returns a stable local error envelope before an explorer or browser session is created, so a programmatic caller gets a repairable boundary instead of malformed input reaching browser work.

As of v0.16.351, direct SDK control values follow the same strict boundary as the documented HTTP API: `force`, `params`, `dry_run`, `sandbox`, and `detail` reject malformed types with `E_INVALID_PARAM` before adapter lookup or browser work. The synchronous `execute()` helper now exposes `sandbox=True` and forwards the same local action preflight. This is local input validation, not evidence of Chrome, live LLM, candidate adapter, or third-party workflow success.

As of v0.16.352, direct SDK `save_session(domain)` accepts only a host with an optional valid port before opening Chrome or writing a session. Empty values, paths, URL credentials, whitespace, and invalid ports return `E_INVALID_PARAM`; ordinary hosts, host:port values, and bracketed IPv6 hosts remain compatible. This local input boundary does not establish Chrome, live LLM, candidate adapter, or third-party workflow success.

As of v0.16.301, invoking a discovered current-schema adapter that cannot register no longer looks like an unknown command. The root CLI returns structured `E_VERIFY_STATIC` details and points to `cliany-site verify <domain> --strict --json`; this is a local static diagnosis, not proof that a browser, site workflow, or LLM provider is ready.

As of v0.16.302, `cliany-site cases --status active` gives each maintained active case a human-readable first-run order: fixed-SHA HTTPS installation, strict verification, only the login declared by that case, and then its declared read-only command. It is guidance only: it does not install, log in, execute, overwrite, or turn an occupied directory into health evidence.

As of v0.16.303, SDK and HTTP callers get the same local adapter preflight before browser startup: invalid adapter directory names return a request error, while unsafe, missing, unreadable, or unloadable installed adapter files return a structured static verification error. This separates a repairable local adapter problem from Chrome, LLM, or third-party workflow readiness.

As of v0.16.304, integrations can perform that same bounded check directly through asynchronous `ClanySite.verify(domain)`, synchronous `verify(domain)`, or `GET /verify?domain=<domain>`. These endpoints provide the CLI's static diagnostics before browser work, preserving `400` for invalid input, `404` for an absent adapter, and `422` for a failed local adapter verification; they do not establish workflow, LLM, or third-party availability.

As of v0.16.305, the installed adapter is also a bounded local trust surface: root CLI registration, strict verification, SDK verification/execution, and HTTP verification/execution reject symbolic-link adapter directories and core files before reading or importing them. The same `security_issue` / `E_VERIFY_STATIC` repair signal remains local-only and does not claim browser, workflow, or provider readiness.

As of v0.16.306, root CLI registration also rejects a symbolic-link manifest before importing commands. SDK `execute` and `POST /execute` check a present manifest and its declared file hashes before browser startup, so a local manifest failure remains a static `E_VERIFY_STATIC` / HTTP `422` repair path rather than a browser, workflow, or provider result.

As of v0.16.307, direct root CLI adapter dispatch also checks a present manifest's declared file hashes before importing `commands.py`. A mismatch is a local `manifest_error` / `E_VERIFY_STATIC` repair path, so all adapter execution surfaces use the same installed-file boundary without claiming browser, workflow, or provider readiness.

As of v0.16.308, direct root CLI adapter dispatch also runs the generated-module source scan before importing `commands.py`. Banned patterns and non-UTF-8 modules now return the same local `security_issue` / `E_VERIFY_STATIC` repair path used by strict verification and SDK/API execution; this remains local-only evidence.

As of v0.16.309, `doctor --json` separates local configuration from a real provider result: `ready_for_explore` remains the compatibility signal for local prerequisites, while `ready_for_live_explore` becomes true only after `doctor --llm-live --require-capability generate_adapters --json` succeeds. Automation can therefore stop before a real `explore` when the provider has not been tested or is unavailable.

As of v0.16.310, the nested `generate_adapters` capability makes that distinction actionable without changing its established local `ready` field: `local_ready` names the local result, while `live_blockers` identifies an omitted or failed live preflight and `next_step` gives the strict preflight command. This prevents a locally configured machine from presenting an untested provider as the next runnable `explore` step.

As of v0.16.311, `local_ready` and `local_blockers` exclude the `llm_live` result. A retryable provider outage can now truthfully report that local prerequisites remain ready while overall generation is blocked by `live_blockers=["llm_live"]`; the strict retry command remains the next step.

As of v0.16.312, candidate doctor evidence bundles, issue templates, the standalone extractor, case validation, and next-iteration artifacts also retain `generate_adapters.local_ready` and `local_blockers`. A blocker handoff can now show healthy local prerequisites beside a failed live provider without weakening the live preflight gate.

As of v0.16.313, the production website's English maintainer translation uses a quote-safe JavaScript delimiter. Apostrophes no longer stop `site/script.js` from parsing and leave the homepage body blank; site regression, `node --check`, and production browser inspection guard the recovery.

As of v0.16.315, that incident check is part of the release system: master CI has a dedicated website JavaScript syntax job, tag preflight repeats it, and strict readiness verifies both commands remain present. This moves a production white-screen failure from post-deploy discovery to pre-publication blocking.

As of v0.16.316, the tag workflow creates each GitHub Release from its reviewed versioned notes file. Strict readiness checks that file's version heading and user-facing content before a tag is pushed, and rejects a workflow that falls back to generated compare-only notes. This keeps GitHub Release and PyPI publication aligned without a post-publication note repair.

As of v0.16.318, public candidate issue bodies retain the doctor evidence values hash and gate state without exposing a maintainer's local source path. When a saved preflight is attached, the handoff separates unfinished package evidence from the provider gate and tells contributors to rerun the strict preflight after provider recovery; it never treats blocked evidence as permission to explore.

As of v0.16.319, candidate issue handoffs make that evidence boundary explicit in both human Markdown and machine-readable primary-task fields, so a public blocker issue no longer says that all evidence is absent when the doctor preflight has already been attached.

As of v0.16.320, planner-generated candidate issue artifacts distinguish attached doctor preflight evidence from still-pending adapter package evidence, including a recovery-and-rerun handoff when the provider is unavailable. This keeps a saved blocker report useful without making candidate exploration runnable.

As of v0.16.321, the repository's CI, release, and dependency-verification workflows use the reviewed checkout, Node, Python, uv, and artifact action updates. The maintenance change is validated by fresh repository CI and release preflight evidence; it does not establish browser, LLM, adapter-package, or third-party workflow readiness.

As of v0.16.322, Dependabot groups GitHub Actions upgrades into one reviewable proposal and no longer carries a stale action-version inventory in its configuration comment. This reduces duplicate dependency branches while preserving the existing CI, release, and live-LLM evidence gates; it does not establish browser, adapter-package, or third-party workflow readiness.

As of v0.16.323, strict release readiness requires the reviewed `actions/setup-python@v7` major in both master CI and tag Release Preflight. This keeps the merged Dependabot action update enforced before publication without changing runtime behavior or establishing browser, adapter-package, live-LLM, or third-party workflow readiness.

As of v0.16.324, the public quickstart links a dated maintainer evidence snapshot for the installed `issues.apache.org` active demo: strict static verification passed, and the declared read-only Apache Spark query returned five results. The snapshot preserves the commands, observed output, and evidence boundary; it is not candidate package, live LLM, online smoke, or current third-party availability evidence.

As of v0.16.325, maintainers can run `scripts/capture_active_demo_evidence.py` for a named active case to produce the same dated snapshot format. It derives the strict verify command and declared read-only JSON command from `cases/manifest.json`, runs the latter only after a successful static envelope, and records a failed or skipped path as nonzero evidence rather than silently publishing a success claim. The helper is a capture workflow, not a claim that the third-party service or candidate promotion gate is continuously available.

As of v0.16.326, `doctor --llm-live --require-capability <capability> --json` preserves the full failed check summary in `error.details` and returns a stable error code for the first hard blocker, such as `E_CDP_UNAVAILABLE`. Automation can now distinguish a missing browser from a provider outage and retry the correct repair path instead of interpreting a generic `E_UNKNOWN` as an actionable capability result.

As of v0.16.327, the same capability gate reports `E_LLM_DISABLED` when the local machine has no LLM key, while retaining `E_LLM_UNAVAILABLE` for a failed provider preflight. Both paths preserve the full checks and summary in `error.details`, so automation can distinguish configuration repair from an upstream retry without weakening the live-LLM gate.

As of v0.16.328, human `doctor --llm-live --require-capability generate_adapters` output names the missing-key configuration repair when the strict gate returns `E_LLM_DISABLED`, instead of presenting it as an upstream outage. `E_LLM_UNAVAILABLE` remains the retry path for provider connectivity; JSON details and the live-LLM gate are unchanged.

The next candidate slice protects an open issue body that already contains a Doctor Preflight Evidence snapshot: an explicit rewrite without the current `--doctor-json` will stop with `doctor_json_required_before_rewrite` instead of replacing real blocker evidence with a placeholder template. This is an issue-audit safety boundary only; it does not create, close, or promote candidate issues.

As of 2026-07-29, the PyPI, npm, and crates.io package-search cases remain candidates. A live LLM preflight is still required before adapter packaging and online smoke work can count as promotion evidence.

As of v0.16.299, ordinary human `doctor` first asks for a live provider preflight before it presents `explore`; an explicit failed live preflight now prints the exact strict retry command, so users can repair the provider and pass the same gate before `explore`. Default doctor does not call a provider, so local configuration is not mistaken for live availability. Candidate promotion has a strict capability gate alongside semantic action replay and data-command evidence checks. Candidate evidence, promotion-plan JSON, and generated public issue templates remain executable-first: `primary_command`, the queue command, and the issue's Primary Evidence Task point to `cliany-site doctor --llm-live --require-capability generate_adapters --json` for `adapter_package`; an unavailable live provider exits nonzero while preserving the diagnostic payload for blocker evidence. `scripts/audit_candidate_issues.py` keeps already-open public candidate issues aligned with that current template through a read-only audit and an explicit reviewed rewrite; an unknown labeled issue is now an `unexpected` blocker rather than silently outside the report. The later explore command remains `task_command`. Explicit `cliany-site verify <domain> --json` now returns `ADAPTER_NOT_FOUND` rather than a successful empty result when that adapter is absent; a marketplace dry run remains only a package preflight, and a duplicate dry-run now returns its incoming `version`, `installed_version`, and `requires_force=true` as a read-only replacement plan rather than installation permission. `installed_version=null` is not an absence claim; `would_replace` remains the presence signal. Doctor now exposes `recommended_commands` for its active demo path and prints the same three copyable commands in its human output when the active demo is absent: fixed-SHA installation, `verify --strict`, then the read-only command. It never runs that path automatically; an occupied target still begins at strict verification and is not represented as healthy. Candidate handoffs now label a future adapter command as not runnable until the package is published, installed, and strictly verified, while the quickstart separates ordinary `doctor` output from JSON-only automation fields. Generated adapters now reject a missing or blank extract selector with `E_PARSE_FAILED`; when their JSON envelope has `ok=false`, they preserve that payload and exit nonzero, while an explicitly declared `expects_nonempty=false` empty result remains successful. Failed structured object-row extraction now adds optional `data.quality.field_blank_rows`, mapping each blank field to 1-based result row numbers so users can locate a field mapping or page-content problem without treating partial data as usable. Server and Docker docs now put the root `--headless` or `--cdp-url` option before both `explore` and `serve`, distinguish launching Chrome for an API service from connecting to an existing remote browser, and list `GET /health` as the service-reachability probe. The probe now also returns the installed service version, while `/doctor` remains the browser and provider readiness check. This is a reliability and handoff improvement, not evidence that any candidate has passed live LLM, packaging, or online smoke validation.

Planned outcomes:

- Promote package-search cases for PyPI, npm, and crates.io after adapter packages and read-only smoke checks are ready.
- Publish downloadable adapter assets that users can install and verify locally, including a pinned HTTPS install path when an asset is available.
- Keep candidate cases clearly labeled until release assets and online smoke evidence exist.
- Improve the public quickstart and website so users can pick a real demo without reading internal maintainer docs.
- Keep live LLM preflight failures visible as blockers instead of treating them as adapter evidence.

## Mid Term: 2026-08-06 to 2026-08-19

The next layer is adapter lifecycle and extraction reliability.

Planned outcomes:

- Make adapter packaging, installation, verification, rollback, and failure hints a documented loop.
- Expand structured extraction quality checks for search and list pages.
- Let generated list/search commands explicitly declare when zero matches are valid: `expects_nonempty=false` returns `ok=true` for that outcome while retaining `data.quality`; the default remains `true`, and the declaration survives later explore merges plus package installation.
- Make common failures easier to understand: LLM provider outage, Chrome/CDP connection, page readiness, selector mismatch, unexpected empty result, and partial data quality.
- Keep generated adapters safe by auditing code before it is written.

## Late Q3: 2026-08-20 to 2026-09-30

The final Q3 checkpoint is 1.0 alpha readiness.

Planned outcomes:

- Document which CLI, JSON envelope, adapter metadata, SDK, and HTTP API surfaces are stable enough to build on.
- Provide copy-paste SDK, HTTP API, headless, and remote CDP examples.
- Mark experimental areas clearly, including Obscura provider support and any remaining schema migration risks.
- Publish an alpha readiness report that lists remaining 1.0 blockers.

## What We Are Not Optimizing For

- Adding more browser or LLM providers before the current real workflows are more reliable.
- Hiding candidate or experimental features as if they were stable.
- Depending on real LLM keys in default PR checks.
- Falling back to brittle CSS selectors when AXTree semantics should drive replay.

## How To Track Progress

- Read [CHANGELOG.md](../CHANGELOG.md) for version-by-version changes.
- Run `cliany-site cases --json` to inspect maintained real-world cases.
- Use `cliany-site doctor --json` before local runs, and `cliany-site doctor --llm-live --require-capability generate_adapters --json` before LLM-backed exploration.
- Follow GitHub Releases and PyPI for published versions.
