#!/usr/bin/env bash
# Render every scene in this folder.  Usage :
#   bash render_all.sh           # low quality preview (default)
#   QUALITY=h bash render_all.sh # full HD
set -euo pipefail

QUALITY="${QUALITY:-l}"     # l / m / h / k
cd "$(dirname "$0")"

declare -a PAIRS=(
    "scene_01_intro.py IntroScene"
    "scene_02_graph_basics.py GraphBasicsScene"
    "scene_03_problem_statement.py ProblemStatementScene"
    "scene_04_brute_force.py BruteForceScene"
    "scene_05_max_flow.py MaxFlowScene"
    "scene_06_karger_mechanism.py KargerMechanismScene"
    "scene_07_cases.py CasesScene"
    "scene_08_probability.py ProbabilityScene"
    "scene_09_comparison.py ComparisonScene"
    "scene_10_conclusion.py ConclusionScene"
)

for pair in "${PAIRS[@]}"; do
    read -r file cls <<< "$pair"
    echo ">>> Rendering $file :: $cls (quality=$QUALITY)"
    manim -q"$QUALITY" "$file" "$cls"
done

echo "Done.  Videos are under  media/videos/  ."
