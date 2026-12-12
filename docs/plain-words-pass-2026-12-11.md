# Plain-words pass on the older site pages, 2026-12-11

What this pass did: the ladder, story, learned and spend pages were reworded for a stranger arriving
from the theories tracker. Jargon was replaced with ordinary words, bare labels (red-team finding
numbers, amendments, review gates, experiment letters) were given a plain phrase, insider terms were
explained where they first appear, and connecting words were put back. The text lives in
`data/project.toml` (stages, findings, timeline, spend notes) and in the four page templates.

Wording only: no fact, number, date, decision or claim was meant to change. Two things were left
alone on purpose because other roadmap tasks own them: every sentence carrying red-team finding
RT-302's wording ("the result was ambiguous"), and the spending total across every vendor.

Also changed: two sentences on the list of sentences allowed to name a tool
(`scripts/tool-names-allowed.toml`) were reworded with their source text. Prediction W1's sentence
on the ladder now uses "held" and "failed" instead of "fires" and "loses", under the rule against
betting language, and the spend page's source line says "checked against" instead of "reconciled
against ... at each phase boundary". The status chips read "Check along the way", "Decided for the
record", "How the work runs" and "Negative result" instead of "Diagnostic", "Ruled for the
record", "Process" and "Null".

Below: the places where jargon was kept because a plain rewrite might change the meaning, and the
rewrites worth checking against the record. These are open for a decision.

## Ladder and spend

- Spend, Amendment A3's cap note: "Option D would draw $27–39 of it" is kept; the note never says what
  Option D was.
- Ladder, Stage 1: the item "Registered result 2026-07-18, relabelled ... the result was ambiguous ...;
  report never subtracted; narrative arm not testable" and the stage's "Adjudicates" text are
  untouched, because they carry RT-302's wording.
- Ladder, Stage 6: "the two-sided question", "the table of felt features" and "MVM-0b with its
  amplifiers" are named but not explained; the record has no one-line definition.
- Spend, the MVM-0a limit note: "5090-secure pricing" was read as the RTX 5090 machines in the
  provider's secure tier; worth confirming.

## Learned page (findings)

Sentences containing "ambiguous", the router argument's missing step (RT-302), and the three
allow-listed tool-name sentences were left untouched by instruction and are not repeated here.

- F1 (the July removal test): "differential +0.156" kept, because I could not confirm what the difference is taken against. "What the controls did show ..." and "The control's margin has an interval that spans zero ..." left whole; "battery" in them is unexplained.
- F1 and F21: "the book" (The Calibration Problem) left unnamed; naming it adds a thing that then needs a link.
- F2 (the Tülu ladder): "base, SFT, DPO, RLVR" kept as stage names.
- F3: "the three-way instrument" and "Gemini's tool cell" sit inside the allow-listed sentence, so untouched.
- F5: "shortcut starvation" and "the revision battery" kept as names; I could not state the pattern safely in one phrase.
- F6: "self-reference, not self-location" kept; these are the theory's own terms.
- F8: "the floor rule" kept; unsure whether the floor is the ownership-blind solver's score or a separate rule.
- F9: "the register index" and "Registered term: not testable (localization)" kept.
- F12: "No non-self cross-turn control can be built that is state-requiring at ceiling: ..." left whole. Best plain reading ("no control task that leaves the self out, spans turns, and can only be solved perfectly by keeping track of what happened earlier") may not match what was ruled.
- F14: "divides by an uncorrected accuracy" and "The marker's rank was chosen first" kept; could not confirm what the accuracy is uncorrected for, or what "rank" means.
- F15: the attenuation-check clause ("fails its pre-stated line on one arm, the re-run says five") left whole; "arm" there may mean a model-and-run pair, so rewording could change the count's meaning.
- F16: "the other-agent condition" and "the own-marker condition" kept as names, undefined.
- F19: "the too-early-position control" and "both twins of a pair" kept.
- F20: "substrate not a testbed" kept as the registered outcome name, with a plain gloss.
- F21: "the reflexivity control" kept; unsure whether it is the speaker-tracking control F1 mentions.
- F24: the four-serious-flaws sentence ("the printed floor on the whole-state transplant lets a model at chance through with a divisor of zero or less ...") left whole.
- F25: the gloss for "the content-transplant control" comes from docs/2026-10-08-decoy-w18-findings.md; worth a check.
- F25, F26: registered outcome words ("the built arms as designed are not references; the measure was not reached"; "instrument returned no reading on the separable mechanism") kept word for word, with plain sentences beside them.
- Note on the JSON: the F4 and F12 title edits include the `title = "` prefix and closing quote, because the bare title text also occurs elsewhere in data/project.toml (line 187, and the ruling title at line 1487).

## Story page (timeline)

### Jargon left on purpose, because a plain rewrite might change the meaning

- 2026-09-21 (follow-up reads): "the exclusion confound is excluded" kept. The record does not say
  which confound this was, so there was nothing safe to say in its place.
- 2026-10-07 (refounding): "the identity bet" and "the reframe" kept without a gloss. Both are
  quoted from the poll's verdict and the record does not define them in one line.
- 2026-10-08 (open questions answered): "the flat built models" kept; meaning not confirmed.
- 2026-10-03 entries: "too-early-position control", "other-agent control", "twins of a pair",
  "the pairing", "site" (glossed once), "mixed model" kept as the design's own names.
- Model names across Sept to Oct: "separable", "entangled", "stirred-in", "half-and-half", "free"
  kept; glossed only where the entry needed it (arm C, arm M).
- Quoted outcome words kept as written: 'substrate not a testbed', 'metric validated, degree not
  read', 'the built arms as designed are not references; the measure was not reached',
  'instrument returned no reading on the separable mechanism'.
- 2026-10-06: "the no-transplant check" kept; "not a veto" rewritten as "cannot stop the experiment
  on its own".
- 2026-10-07: "by API" kept (how the poll was run).
- 2026-10-17: "the Calibration Problem repository" kept.
- Ids left without a plain phrase: Amendment A1 and A2 (2026-08-09, 08-16), Options B and E
  (2026-09-17), K0 (2026-09-14, glossed only as "stopping condition"), H_scale, gate (iii)
  (glossed as "the check for an ownership fingerprint", already in the title), MVM-0 / MVM-0a
  (glossed once on 2026-08-07), S4b (glossed as a stop), W1 to W3 (already glossed).
- Tulu-3-8B-SFT (2026-07-13) and "Mac mini" kept: they were already there; no new tool names added.

### Rewrites that need a check against the record

- 2026-11-21: the headline figure glossed as "how many of the predictions that set a theory apart
  from its rivals have been tested at all", from the 2026-11-20 entry's "distinguishing
  predictions". Confirm the 53 are all distinguishing predictions.
- 2026-10-24 (result): "template conditions" rendered as "the conditions in the test's template".
- 2026-10-08 (refounding added): "construction line" glossed as "systems built to a known design".
- 2026-09-26: "a four-fifths floor on the read that nominates the ownership subspace" rendered as
  "the read that picks out which marker word is the model's own must score at least four fifths".
- 2026-09-20 (step 4): "the loss condition fired" kept as a separate clause, not joined with
  "because" to the closing as not testable, since the record does not state the causal link in
  so many words.
- 2026-09-17: "fenced" rendered as "fenced off".
- 2026-08-19: "construct problem is total" rendered as "so the register stands for nothing it was
  meant to". This is the riskiest reading in the pass.
- 2026-08-15: "Secure 5090" rendered as "a rented 5090 graphics card on the provider's secure tier".
- 2026-07-18: the title keeps the original July verdict (router, not centre) in plain words; the
  later relabelling as ambiguous is not touched here.
- 2026-07-12: "narrative causally confirmed" rendered as "the narrative self's role confirmed by
  cause, not only by correlation".
- 2026-07-01: RT-09 glossed as "a control for self-reference by any speaker, not only the model",
  from "generic-speaker reflexivity control".
- 2026-07-15: "pre-lock bench bundle" rendered as "the test-bench work due before the thresholds
  were fixed".

### Left untouched by instruction

The allow-listed spend sentences, the total-across-every-vendor sentence on 2026-10-18, and
dated betting words (bet, wager) where they already stood. No timeline sentence contains
"ambiguous" or RT-302.

## Settled 2026-12-11

John chose the planning session's wording for the two open readings ("Use your wording for both and merge 251"). The third reading was confirmed from the record.

- **Option D** is defined on the site's own list of options: "Option D: grammar redesign with a scaffolded intermediate query". The spend note now says "Option D, a redesign of the task's grammar, would draw $27–39 of it".
- **5090-secure pricing** is the reading given above, confirmed by `docs/2026-10-09-reruns-10m-run-record.md`: "All three were RTX 5090s, secure cloud". No change.
- **2026-08-19:** the source is the review bundle of 2026-09-20, Thread 4, "the register lesion" (`docs/reviews/2026-09-20-program-review/bundle-2-record.md`). Its pre-stated branch says the problem is "total rather than partial" if the pilot's binding survives the lesion, and it did: no observed binding anywhere in the 30M data depended on the register. The title now reads "so the register was never doing the job the test was built to measure, not even in the one run that looked like a success (the record calls this a total construct problem)".
