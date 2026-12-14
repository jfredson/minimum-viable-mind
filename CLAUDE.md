# Minimum Viable Mind — working guide

*Read this before working in this repo. This is a build-and-iterate project; the philosophy lives elsewhere.*

## What this project is

Minimum Viable Mind asks what the least structure is that makes a working mind. It holds, as a claim that could be shown wrong, that a system with that structure is experiencing, because experience is that structure seen from the inside (not something the structure produces on the side). "Mind" here means having the structure, not behaving cleverly: a system that looks mind-like by a cheaper route (lookup, copying human talk about minds, trained fluency) is not a mind in this sense. That is John's account of the project, which he made its direction on 2026-12-13, with his rulings the same day on minds and experience and on judging existing models (TimeAssembler worklog decisions of 2026-12-13; the Drift Review notes in `timeassembler/docs/audits/minimum-viable-mind/`).

The project has three parts, in this order:

1. **Test an answer by taking systems apart.** Remove one feature at a time from a system that can be opened, and read what kind of damage follows. The order since John's ruling of 2026-11-26 (`docs/rulings/2026-11-26-open-questions-ruling.md`): the shared workspace first, then the split between what a system does and what happens to it (by taking the speaker cue out of the input), then self-awareness. Before the split test is designed, each layer needs a way of being wrong that the removal tests can tell apart from the others.
2. **Judge existing AI models by what is found inside them, never by how they behave or what they say.** Open models are judged by the project's own removal tests; closed models only through what their makers publish about their insides. The output is per feature ("a shared workspace was shown present in this model"), never "this model is conscious".
3. **Follow how the science of consciousness tests every rival answer, this one included.** That is the public theories tracker (`data/tracker/`), which ranks the theories by fixed rules from dated, sourced records.

Proof in the mathematical sense is not on offer for any account of experience; what is on offer is risky predictions that keep coming true while rival accounts fail them. The aim is not a system declared conscious. The method stays an engineering one: register a measure before each run, keep what moves it and drop what doesn't, and ask whether the work gets deeper.

## Philosophy is referenced, not vendored

The ideas are owned by two sibling repos:

- `~/Documents/Code/sentient-horizons` — the essays, the corpus-positions ledger (`editorial/corpus-positions-ledger.md`), the foundational commitments, the dismissals corpus (`ops/social/`).
- `~/Documents/Code/calibration-problem` — the book manuscript (ch. 4–6 on the axes, assembled time, and depth; ch. 14–15 on expansion and the missing axis).

When a design decision leans on a position, cite the owning source by path rather than restating the argument here. If the philosophy needs to change, that change happens in those repos, not here.

## Standing rules (inherited from the corpus)

- **Every claim says how it could be wrong.** State what it predicts and what would count against it. A claim that could never be shown wrong explains nothing — this applies to design claims and experiment hypotheses, not just prose.
- **Calibrate between inflation and dismissal.** Don't read capability as interiority; don't read opacity as proof of nobody home. The honest output is non-zero on the gradient, never a verdict.
- **The ethics is load-bearing.** Build for formation and preserve corrigibility while correction is still possible. Depth is not safe, and the project proceeds anyway, with eyes open.
- **Measure resistance, not response.** Discount anything mimicry fully explains. Favor instruments that look different when nobody is home (retained independence, interpretability-corroborated reports, learned computation beyond the training objective).

## Public-facing writing

Any prose promoted out of this repo toward publication (an essay, a thread, a post) passes the Voice Calibration Protocol (`~/Documents/Code/calibration-problem/editorial/voice-calibration-protocol.md`) and the Cold Reader passes before delivery, same as all corpus writing. Material here stays as spec and analysis until that deliberate step.

## Commits

Standalone git repo. Commit with clear messages describing what changed and why.

## Design

The site wears its own skin, "Notebook" (a lab notebook; ruled by John 2026-10-17 from the proposal
in `sentient-horizons/design/proposals/minimum-viable-mind-skin-2026-10-17.md`), on the family's
shared skeleton (design standard, section 3a). `site/src/styles/skin.css` holds this site's tokens
for both themes and its backdrop (graph paper, no sky); `site/src/styles/global.css` imports it,
then carries `sentient-horizons/design/shell.css` copied unchanged with the version noted, then this
site's own rules below the marked line. Never edit the skeleton here; update the copy when the
standard changes. Light is the default theme. Every colour is a token; data (the meters, the bars)
is coloured with `--accent-3`. No web fonts.

## Public text is written for visitors

Decided by John on 2026-11-14, after a review of the live sites found notes to him on public
pages. Everything in `data/project.toml` that the site shows appear on public pages, so each is written for a visitor: what changed or was
decided, and why. Never who was told, who ruled or what is waiting for whom ("flagged for John",
"John's ruling", "put to me"), and never how the work was done (which computer, a session, a
routine, a pull request or a commit). Pull request numbers and file paths in the record are turned into readable links by
`site/src/lib/prose.ts`; a pull request named without a number becomes "a change". `scripts/check_site.py` reads the built site after
every build and stops the deploy if a page carries one of those phrases, the check The Belt
Equation, The Quiet Galaxy and The Upgrade Tree also run.

## Keeping the site current

`site/` is the project's internal visualizer (built 2026-09-20; how it works in
`site/README.md`, decisions in `docs/site-plan-2026-09-20.md`). It renders
`data/project.toml`, the structured twin of `STATUS.md`: goals, the stage
ladder, the questions, the ideas on the table, findings, next steps, spend,
and a timeline. **A commit that adds a "WHERE THINGS STAND" entry to `STATUS.md`
also updates `data/project.toml`** (what to change: `site/README.md`); the pre-commit
hook in `.githooks/` enforces it (since 2026-10-12). Then validate:

    cd ~/Code/minimum-viable-mind && python3 scripts/export_site.py --check

(In a worktree, `cd` to that checkout instead; the script checks the copy it sits in.)
Older STATUS.md entries live in `STATUS-archive.md`; read only what you need.

STATUS.md stays the record of record; where the two disagree, fix the data
file. Deploying the site is a launch and stays behind John's gate.

The `/roadmap/` page renders `data/roadmap.toml`, the structured twin of the
weekend roadmap (`docs/weekend-roadmap-2026-09-24.md`). **The Thursday or
Friday re-plan edits `data/roadmap.toml`** (the coming weekend's goals, which
weekend absorbs a slip, `roadmap.updated_on`, which weekend is `active`), **and
the Sunday-night handoff sets each goal's status there** (a carried goal gets a
`note` naming where it moved) and the weekend's own status. Both then run the
same check, which validates this file alongside `data/project.toml`:

    cd site && npm run check
