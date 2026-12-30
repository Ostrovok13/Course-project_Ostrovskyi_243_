# Course Project — Defense Presentation Outline

A slide-by-slide structure for the 5-7 minute defense presentation (see
[`brief.md`](../brief.md)). Each slide below states its purpose and which
part of [`rubric.md`](../rubric.md)'s scoring it exists to demonstrate —
use this to check, before you rehearse, that every slide is pulling its
own weight toward the defense score (RЗР, 40 points).

Target: ~9 slides, 30-45 seconds each when spoken, leaving the rest of your
5-7 minutes for a natural pace and a breath between sections — not a hard
per-slide timer.

| # | Slide | Content | Rubric link |
|---|---|---|---|
| 1 | **Title** | Project title, your name and group, supervisor, discipline | — (orientation only) |
| 2 | **Problem & motivation** | What real problem this addresses, in 1-2 sentences; why it's worth solving | ТМЗ — shows you understand *why* this topic, not just *what* |
| 3 | **Goal & objectives** | One outcome sentence (goal) + the 3-5 objectives from your project charter | ТМЗ |
| 4 | **Method** | Which AI method/approach, and *why this one* over an obvious alternative — one sentence of theoretical justification, not a lecture | ТО |
| 5 | **Solution & architecture** | A diagram or short pipeline sketch of what you built; 1-2 nontrivial implementation decisions | ТР |
| 6 | **Baseline & comparison method** | What the baseline is, why it's a fair floor, same-split/same-protocol discipline | АРВ (sets up slide 7) |
| 7 | **Results** | The comparison table or chart — baseline vs. your solution, the actual numbers | ТР, АРВ |
| 8 | **Analysis & conclusions** | What the gap means, whether it held up across runs, one named limitation | АРВ — the limitation is not optional, see below |
| 9 | **What's next** | One concrete next step you'd take with more time, and why | Signals the depth the 40-point band explicitly rewards |

## Why slide 8's limitation is not optional

The top defense band in [`rubric.md`](../rubric.md) explicitly rewards a
student who "demonstrates a deep understanding of the decisions made" and
gives "complete and well-argued" answers. Naming your own comparison's
limitation on the slide — before an examiner has to ask about it — is the
single clearest way to demonstrate that understanding preemptively, and it
converts a potential weak point in your defense into a strength. A defense
that only shows favorable numbers and has no answer when asked "what would
break this result?" reads as exactly the "fragmentary... only familiar
with individual parts" pattern in the lower bands.

## Timing discipline

- **5-7 minutes total, presentation only** — Q&A is separate and not
  timed the same way.
- Rehearse out loud, timed, at least twice before your defense (session
  5.5 covers this in full). If you consistently run over, cut *content*
  from the "method" or "architecture" slides first — those are the two
  places a defense usually over-explains — never cut the results or
  analysis slides short to make up time.
- One slide, one main idea. If a slide needs more than ~45 seconds to
  explain out loud, it's covering two ideas — split it or trim it.

## What NOT to put in a slide

- Full code listings — describe the approach, don't read code aloud.
- A wall of bullet points restating what's already in the report — the
  presentation is your *argument*, the report is the *record*.
- Any claim you can't immediately back up if asked "how do you know?" —
  every number on slide 7 should be one you can explain the origin of on
  the spot (this is the same academic-integrity expectation from
  `brief.md`, applied to your own numbers).

See lesson
[5.5](../../modules/05-course-project/5.5-group_work-course-project-defense/README.md)
for the full rehearsal process and a pre-defense self-assessment checklist
built directly from this rubric.
