# Randomized Min-Cut : Scene-by-Scene Animation

Course : **IT584 – Approximation Algorithms**
Team   : Nilesh Mori (202301473), Harsh Maheriya (202301470)
Guide  : Prof. Rachit Chaya

This folder contains a **scene-by-scene** Manim animation that
tells the full Randomized Min-Cut story.  Each Python file is a
standalone Manim `Scene` so you can render them in any order,
iterate on one chapter without touching the others, and easily
swap scenes around during editing.

## File index

| # | File | Manim class | What it shows |
|---|------|-------------|----------------|
| 1  | `scene_01_intro.py`             | `IntroScene`             | Course title, team, guide, teaser graph |
| 2  | `scene_02_graph_basics.py`      | `GraphBasicsScene`       | Vertices, edges, multigraphs |
| 3  | `scene_03_problem_statement.py` | `ProblemStatementScene`  | Formal min-cut definition + sweeping cut |
| 4  | `scene_04_brute_force.py`       | `BruteForceScene`        | Approach #1 – enumerate partitions, `O(2^n · m)` |
| 5  | `scene_05_max_flow.py`          | `MaxFlowScene`           | Approach #2 – Max-Flow / Min-Cut, `O(n · m · Flow)` |
| 6  | `scene_06_karger_mechanism.py`  | `KargerMechanismScene`   | Karger's contraction rules + dry run |
| 7  | `scene_07_cases.py`             | `CasesScene`             | Best / worst / medium cases (2-3 examples each) |
| 8  | `scene_08_probability.py`       | `ProbabilityScene`       | Telescoping proof → `2 / n(n-1)` + amplification |
| 9  | `scene_09_comparison.py`        | `ComparisonScene`        | Karger vs Karger-Stein vs Stoer-Wagner vs Max-Flow |
| 10 | `scene_10_conclusion.py`        | `ConclusionScene`        | "Can we do it?" – final summary + credits |

`common.py` is a small shared module with the colour palette and a
few tiny helpers (`make_title`, `bullet_list`, `info_panel`,
`fade_everything`).  Every scene imports from it so the visual
theme stays consistent across the whole video.

## Rendering

Make sure Manim Community is installed:

```bash
pip install manim networkx numpy
```

Then render any scene you like.  From inside this folder:

```bash
# Quick preview (low quality):
manim -pql scene_01_intro.py IntroScene

# Final 1080p 60fps render (matches the plan):
manim -qh --fps 60 scene_06_karger_mechanism.py KargerMechanismScene
```

`-p` auto-plays the video when it finishes, `-q{l|m|h|k}` picks
low/medium/high/4K quality.

### Render every scene in one go

```bash
bash render_all.sh          # uses -ql by default
QUALITY=h bash render_all.sh  # full HD
```

### Smoke-test without writing video

`--dry_run` validates that each scene executes end-to-end but does
not produce an mp4 – great for CI / quickly catching regressions:

```bash
manim render --dry_run -ql scene_03_problem_statement.py ProblemStatementScene
```

## Final video assembly

Manim writes every rendered scene to
`media/videos/<file>/<quality>/<ClassName>.mp4`.
To concatenate the 10 scenes into a single video, the easiest way
is `ffmpeg` with a concat list, e.g.:

```bash
bash render_all.sh
ls media/videos/**/480p15/*.mp4 | sort > clips.txt
sed -i "s/^/file '/" clips.txt && sed -i "s/$/'/" clips.txt
ffmpeg -f concat -safe 0 -i clips.txt -c copy final_min_cut.mp4
```

## Design system

Colours and spacing live in `common.py`.  The palette is aligned
with the "GitHub dark" look used across the older scripts in
`src/` (`manim_v9.0.py`, `manim_v11.py` etc.) so this folder can
co-exist with them.
