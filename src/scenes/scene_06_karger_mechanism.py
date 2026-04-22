"""
Scene 6 - Karger's Algorithm : The Mechanism
============================================

The star of the show.  We introduce edge *contraction* step by step
using a tiny 4-node graph, then run Karger's algorithm from start
to finish and read off the cut that survives.

The order we walk through:

    1. Pseudocode of Karger(G)
    2. What "contract(u, v)" actually does
        - merge the two endpoints
        - delete self-loops
        - keep parallel edges
    3. A complete dry run on a 4-node graph

Render:
    manim -qh scene_06_karger_mechanism.py KargerMechanismScene
"""

from manim import (
    Scene,
    Text,
    MathTex,
    VGroup,
    Graph,
    Line,
    RoundedRectangle,
    SurroundingRectangle,
    ArcBetweenPoints,
    Create,
    Write,
    FadeIn,
    FadeOut,
    Transform,
    ReplacementTransform,
    Indicate,
    UP,
    DOWN,
    LEFT,
    RIGHT,
    ORIGIN,
    config,
)
import numpy as np

from common import (
    BG_COLOR,
    NODE_COLOR,
    EDGE_COLOR,
    ACTIVE_COLOR,
    ALERT_COLOR,
    GOOD_COLOR,
    MATH_COLOR,
    TEXT_COLOR,
    MUTED_COLOR,
    PANEL_COLOR,
    make_title,
    info_panel,
    fade_everything,
)

config.background_color = BG_COLOR
config.frame_width = 16
config.frame_height = 9


class KargerMechanismScene(Scene):
    def construct(self):
        title = make_title("Chapter 5 : Karger's Randomized Contraction")
        self.play(FadeIn(title), run_time=1.0)

        # ---- 1. Pseudocode ---------------------------------------------
        pseudo_lines = [
            ("KARGER(G) :", ACTIVE_COLOR),
            ("    while G has more than 2 super-nodes :", TEXT_COLOR),
            ("        pick an edge e = (u, v) uniformly at random", TEXT_COLOR),
            ("        contract(u, v)", TEXT_COLOR),
            ("    return the number of edges left between the 2 super-nodes", TEXT_COLOR),
        ]
        code = VGroup()
        for txt, col in pseudo_lines:
            code.add(
                Text(txt, font_size=26, color=col, font="Monospace")
            )
        code.arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        code_box = SurroundingRectangle(
            code, color=ACTIVE_COLOR, buff=0.35, corner_radius=0.2
        )
        code_group = VGroup(code_box, code)
        code_group.next_to(title, DOWN, buff=0.7)
        self.play(Create(code_box), run_time=0.8)
        for line in code:
            self.play(FadeIn(line, shift=RIGHT * 0.2), run_time=0.8)
        self.wait(2.0)
        self.play(FadeOut(code_group), run_time=0.8)

        # ---- 2. What "contract" does -----------------------------------
        rules_title = Text(
            "What does  contract(u, v)  actually do ?",
            font_size=30,
            color=ACTIVE_COLOR,
            weight="BOLD",
        ).next_to(title, DOWN, buff=0.6)
        rules = VGroup(
            Text("(a)  replace u and v with a single super-node uv",
                 font_size=26, color=TEXT_COLOR),
            Text("(b)  every edge incident to u or v now touches uv",
                 font_size=26, color=TEXT_COLOR),
            Text("(c)  delete self-loops (edges from uv to itself)",
                 font_size=26, color=TEXT_COLOR),
            Text("(d)  KEEP parallel edges - they count !",
                 font_size=26, color=ALERT_COLOR, weight="BOLD"),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        rules.next_to(rules_title, DOWN, buff=0.5).to_edge(LEFT, buff=1.2)

        self.play(FadeIn(rules_title), run_time=0.8)
        for r in rules:
            self.play(FadeIn(r, shift=RIGHT * 0.3), run_time=0.9)
            self.wait(0.25)
        self.wait(1.8)
        self.play(FadeOut(rules_title), FadeOut(rules), run_time=0.8)

        # ---- 3. A full dry run on a 4-node graph -----------------------
        nodes = [1, 2, 3, 4]
        edges = [(1, 2), (2, 3), (3, 4), (4, 1), (1, 3)]
        g = Graph(
            nodes,
            edges,
            labels=True,
            layout="circular",
            vertex_config={
                "radius": 0.5,
                "color": NODE_COLOR,
                "fill_opacity": 1.0,
            },
            edge_config={"stroke_color": EDGE_COLOR, "stroke_width": 6},
        ).scale(1.8)
        g.shift(DOWN * 0.3 + LEFT * 2.0)

        # status panel on the right
        box = RoundedRectangle(
            corner_radius=0.2,
            width=5.6,
            height=2.2,
            color=ACTIVE_COLOR,
            fill_color=PANEL_COLOR,
            fill_opacity=0.92,
            stroke_width=2,
        )
        box.to_edge(RIGHT, buff=0.6).shift(UP * 1.2)
        header = Text("Status", font_size=22, color=ACTIVE_COLOR, weight="BOLD")
        header.next_to(box.get_top(), DOWN, buff=0.18)

        self.play(Create(g), FadeIn(box), FadeIn(header), run_time=2.0)

        def set_status(msg, color=TEXT_COLOR):
            lines = msg.split("\n")
            txt = VGroup(
                *[Text(l, font_size=22, color=color) for l in lines]
            ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
            txt.move_to(box.get_center()).shift(DOWN * 0.15)
            return txt

        status = set_status("Start : 4 nodes, 5 edges.", TEXT_COLOR)
        self.play(FadeIn(status), run_time=0.6)
        self.wait(1.2)

        # ---- Step 1 : contract edge (1, 2) -----------------------------
        new_status = set_status("Step 1: random edge = (1, 2)\nHighlighting...", ACTIVE_COLOR)
        self.play(Transform(status, new_status), run_time=0.7)
        self.play(
            g.edges[(1, 2)].animate.set_color(ACTIVE_COLOR).set_stroke(width=10),
            run_time=0.8,
        )
        self.wait(1.0)

        new_status = set_status("Merging  2  into  1 ...", ACTIVE_COLOR)
        self.play(Transform(status, new_status), run_time=0.6)
        self.play(
            g.vertices[2].animate.move_to(g.vertices[1].get_center()),
            run_time=2.0,
        )
        self.wait(0.6)

        # self loop (1, 2) removed; parallel edge via (2, 3) now shares node with (1, 3)
        new_status = set_status(
            "Self-loop 1-2 removed.\nEdges (1,3) and old(2,3) now parallel.",
            GOOD_COLOR,
        )
        self.play(Transform(status, new_status), run_time=0.7)
        self.play(FadeOut(g.edges[(1, 2)]), run_time=0.7)

        # highlight the parallel edges (1,3) and (2,3) (which visually both go to 3)
        self.play(
            g.edges[(2, 3)].animate.set_color(ALERT_COLOR).set_stroke(width=8),
            g.edges[(1, 3)].animate.set_color(ALERT_COLOR).set_stroke(width=8),
            run_time=0.8,
        )
        self.wait(1.5)
        # restore to normal style
        self.play(
            g.edges[(2, 3)].animate.set_color(EDGE_COLOR).set_stroke(width=6),
            g.edges[(1, 3)].animate.set_color(EDGE_COLOR).set_stroke(width=6),
            run_time=0.5,
        )

        # ---- Step 2 : contract edge (3, 4) -----------------------------
        new_status = set_status("Step 2: random edge = (3, 4)", ACTIVE_COLOR)
        self.play(Transform(status, new_status), run_time=0.6)
        self.play(
            g.edges[(3, 4)].animate.set_color(ACTIVE_COLOR).set_stroke(width=10),
            run_time=0.7,
        )
        self.wait(0.8)

        new_status = set_status("Merging  4  into  3 ...", ACTIVE_COLOR)
        self.play(Transform(status, new_status), run_time=0.6)
        self.play(
            g.vertices[4].animate.move_to(g.vertices[3].get_center()),
            run_time=1.6,
        )
        self.wait(0.8)

        new_status = set_status("Self-loop 3-4 removed.", GOOD_COLOR)
        self.play(Transform(status, new_status), run_time=0.5)
        self.play(FadeOut(g.edges[(3, 4)]), run_time=0.7)
        self.wait(0.8)

        # ---- Result : two super-nodes remain ---------------------------
        new_status = set_status(
            "Only 2 super-nodes left.\nCut size = remaining edges.",
            ACTIVE_COLOR,
        )
        self.play(Transform(status, new_status), run_time=0.7)

        # remaining edges that connect super-node {1,2} with {3,4}:
        # (2, 3), (1, 3), (4, 1)  -> 3 parallel edges
        remaining = VGroup(
            g.edges[(2, 3)],
            g.edges[(1, 3)],
            g.edges[(4, 1)],
        )
        self.play(
            remaining.animate.set_color(ALERT_COLOR).set_stroke(width=9),
            run_time=0.9,
        )
        cut_text = Text(
            "Cut returned by this run = 3",
            font_size=28,
            color=ALERT_COLOR,
            weight="BOLD",
        ).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(cut_text), run_time=0.9)
        self.wait(2.4)

        small = Text(
            "(True min-cut of this graph = 2.  A single run of Karger may miss it.)",
            font_size=20,
            color=MUTED_COLOR,
        ).next_to(cut_text, UP, buff=0.15)
        self.play(FadeIn(small), run_time=0.9)
        self.wait(2.5)

        fade_everything(self)
