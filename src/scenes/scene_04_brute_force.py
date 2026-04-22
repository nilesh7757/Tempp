"""
Scene 4 - Brute-Force Enumeration
=================================

The most obvious algorithm: try every possible way to split V into
two non-empty sets and keep the smallest one.  We enumerate a few
such partitions on a 6-node graph, highlight the one that is
minimum, and then write down the running time to show just how bad
this is.

Render:
    manim -qh scene_04_brute_force.py BruteForceScene
"""

from manim import (
    Scene,
    Text,
    MathTex,
    VGroup,
    Graph,
    Rectangle,
    SurroundingRectangle,
    Create,
    Write,
    FadeIn,
    FadeOut,
    Transform,
    ReplacementTransform,
    UP,
    DOWN,
    LEFT,
    RIGHT,
    ORIGIN,
    config,
)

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
    fade_everything,
)

config.background_color = BG_COLOR
config.frame_width = 16
config.frame_height = 9


class BruteForceScene(Scene):
    def construct(self):
        title = make_title("Chapter 3 : Approach #1  -  Brute Force")
        self.play(FadeIn(title), run_time=1.1)

        # ---- 1. The idea in words ---------------------------------------
        idea = VGroup(
            Text("Idea:", font_size=34, color=ACTIVE_COLOR, weight="BOLD"),
            Text(
                "Try every non-empty proper subset S of V.",
                font_size=28,
                color=TEXT_COLOR,
            ),
            Text(
                "For each S, count the edges that cross from S to V \\ S.",
                font_size=28,
                color=TEXT_COLOR,
            ),
            Text(
                "Return the smallest count seen.",
                font_size=28,
                color=TEXT_COLOR,
            ),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        idea.next_to(title, DOWN, buff=0.7).to_edge(LEFT, buff=1.0)

        for row in idea:
            self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=1.0)
            self.wait(0.25)
        self.wait(1.5)
        self.play(FadeOut(idea), run_time=0.8)

        # ---- 2. Enumerate a few partitions on a 6-node graph ------------
        pos = {
            1: [-4.5,  1.8, 0],
            2: [-5.5, -0.2, 0],
            3: [-4.0, -1.8, 0],
            4: [ 4.0,  1.8, 0],
            5: [ 5.5, -0.2, 0],
            6: [ 4.0, -1.8, 0],
        }
        nodes = list(pos.keys())
        edges = [
            (1, 2), (2, 3), (1, 3),    # left triangle
            (4, 5), (5, 6), (4, 6),    # right triangle
            (3, 4), (2, 5),            # bridges
        ]
        g = Graph(
            nodes,
            edges,
            labels=True,
            layout=pos,
            vertex_config={
                "radius": 0.34,
                "color": NODE_COLOR,
                "fill_opacity": 1.0,
            },
            edge_config={"stroke_color": EDGE_COLOR, "stroke_width": 5},
        )
        self.play(Create(g), run_time=2.0)

        # Attempts panel - shows candidate S and |delta(S)|
        panel_title = Text(
            "Try S  ->  |delta(S)|",
            font_size=26,
            color=ACTIVE_COLOR,
            weight="BOLD",
        )
        rows = VGroup(panel_title).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        rows.to_corner(UP + RIGHT).shift(DOWN * 0.8 + LEFT * 0.4)
        self.play(FadeIn(rows), run_time=0.6)

        def try_partition(subset, crossing, color, is_optimal=False):
            # colour nodes inside S
            s_anims = [
                g.vertices[v].animate.set_fill(color, opacity=1.0)
                for v in subset
            ]
            # colour crossing edges
            e_anims = []
            for (u, v) in crossing:
                key = (u, v) if (u, v) in g.edges else (v, u)
                e_anims.append(
                    g.edges[key].animate.set_color(color).set_stroke(width=9)
                )
            self.play(*s_anims, *e_anims, run_time=0.9)

            label = Text(
                f"S = {{{', '.join(str(x) for x in subset)}}}   ->   {len(crossing)}",
                font_size=22,
                color=color if is_optimal else TEXT_COLOR,
                weight="BOLD" if is_optimal else "NORMAL",
            )
            rows.add(label)
            rows.arrange(DOWN, aligned_edge=LEFT, buff=0.22)
            rows.to_corner(UP + RIGHT).shift(DOWN * 0.8 + LEFT * 0.4)
            self.play(FadeIn(label, shift=LEFT * 0.3), run_time=0.7)
            self.wait(1.6)

            if not is_optimal:
                # reset colors before the next attempt
                s_reset = [
                    g.vertices[v].animate.set_fill(NODE_COLOR, opacity=1.0)
                    for v in subset
                ]
                e_reset = []
                for (u, v) in crossing:
                    key = (u, v) if (u, v) in g.edges else (v, u)
                    e_reset.append(
                        g.edges[key].animate.set_color(EDGE_COLOR).set_stroke(width=5)
                    )
                self.play(*s_reset, *e_reset, run_time=0.6)

        try_partition([1], [(1, 2), (1, 3)], ALERT_COLOR)
        try_partition([1, 2], [(2, 3), (1, 3), (2, 5)], ALERT_COLOR)
        try_partition([1, 2, 3], [(3, 4), (2, 5)], GOOD_COLOR, is_optimal=True)

        winner = Text(
            "Minimum cut size  =  2  (the two bridges).",
            font_size=26,
            color=GOOD_COLOR,
        ).to_edge(DOWN, buff=0.6)
        self.play(FadeIn(winner), run_time=1.0)
        self.wait(2.2)

        # ---- 3. Why it is unusable at scale -----------------------------
        self.play(
            FadeOut(g),
            FadeOut(rows),
            FadeOut(winner),
            run_time=0.9,
        )

        complexity = VGroup(
            Text("Running time", font_size=32, color=ACTIVE_COLOR, weight="BOLD"),
            MathTex(
                r"T(n) \;=\; \Theta\!\big(2^{\,n-1} \cdot m\big)",
                font_size=58,
                color=MATH_COLOR,
            ),
            Text(
                "n = 30  nodes  ->  ~ 5 * 10^8 subsets",
                font_size=26,
                color=TEXT_COLOR,
            ),
            Text(
                "n = 60  nodes  ->  ~ 5 * 10^17 subsets  (impossible)",
                font_size=26,
                color=ALERT_COLOR,
            ),
        ).arrange(DOWN, buff=0.45)
        complexity.move_to(ORIGIN)

        for item in complexity:
            self.play(FadeIn(item, shift=UP * 0.3), run_time=1.1)
            self.wait(0.5)

        verdict = Text(
            "Correct, but completely unusable beyond tiny graphs.",
            font_size=28,
            color=ALERT_COLOR,
        ).to_edge(DOWN, buff=0.7)
        box = SurroundingRectangle(
            verdict, color=ALERT_COLOR, buff=0.25, corner_radius=0.15
        )
        self.play(Write(verdict), Create(box), run_time=1.8)
        self.wait(3.0)

        fade_everything(self)
