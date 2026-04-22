"""
Scene 5 - Approach #2 : Max-Flow / Min-Cut
==========================================

The classical deterministic approach.  For a *fixed* source s and
sink t, Max-Flow = Min-Cut (Ford-Fulkerson, 1956).  To find the
*global* min-cut we have to pin one vertex as s and run max-flow
n - 1 times, one per possible t.  We animate water-like flow on a
small s-t graph, saturate it, then show the resulting bottleneck
(min s-t cut) and finally the complexity.

Render:
    manim -qh scene_05_max_flow.py MaxFlowScene
"""

from manim import (
    Scene,
    Text,
    MathTex,
    VGroup,
    Graph,
    Arrow,
    SurroundingRectangle,
    DashedLine,
    Circle,
    Create,
    Write,
    FadeIn,
    FadeOut,
    Indicate,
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
    make_title,
    fade_everything,
)

config.background_color = BG_COLOR
config.frame_width = 16
config.frame_height = 9


class MaxFlowScene(Scene):
    def construct(self):
        title = make_title("Chapter 4 : Approach #2  -  Max-Flow / Min-Cut")
        self.play(FadeIn(title), run_time=1.1)

        # ---- 1. Theorem card --------------------------------------------
        theorem = VGroup(
            Text(
                "Ford-Fulkerson (1956) :",
                font_size=32,
                color=ACTIVE_COLOR,
                weight="BOLD",
            ),
            MathTex(
                r"\text{max-flow}(s, t) \;=\; \text{min } s\!-\!t \text{ cut}(s, t)",
                font_size=44,
                color=MATH_COLOR,
            ),
        ).arrange(DOWN, buff=0.4)
        theorem.next_to(title, DOWN, buff=0.6)
        self.play(FadeIn(theorem), run_time=1.6)
        self.wait(1.8)
        self.play(FadeOut(theorem), run_time=0.8)

        # ---- 2. An s-t graph --------------------------------------------
        pos = {
            "s":  [-5.5,  0.0, 0],
            "a":  [-2.5,  1.8, 0],
            "b":  [-2.5, -1.8, 0],
            "c":  [ 1.0,  1.8, 0],
            "d":  [ 1.0, -1.8, 0],
            "t":  [ 4.5,  0.0, 0],
        }
        nodes = list(pos.keys())
        edges = [
            ("s", "a"), ("s", "b"),
            ("a", "c"), ("b", "d"),
            ("a", "d"), ("b", "c"),
            ("c", "t"), ("d", "t"),
        ]
        g = Graph(
            nodes,
            edges,
            labels=True,
            layout=pos,
            vertex_config={
                "radius": 0.40,
                "color": NODE_COLOR,
                "fill_opacity": 1.0,
            },
            edge_config={"stroke_color": EDGE_COLOR, "stroke_width": 5},
        )
        # colour source / sink
        g.vertices["s"].set_fill(GOOD_COLOR, opacity=1.0)
        g.vertices["t"].set_fill(ALERT_COLOR, opacity=1.0)

        self.play(Create(g), run_time=2.2)

        s_label = Text("source", font_size=22, color=GOOD_COLOR).next_to(
            g.vertices["s"], UP, buff=0.15
        )
        t_label = Text("sink", font_size=22, color=ALERT_COLOR).next_to(
            g.vertices["t"], UP, buff=0.15
        )
        self.play(FadeIn(s_label), FadeIn(t_label), run_time=0.6)

        # ---- 3. Push flow along three augmenting paths ------------------
        def push_path(path, color=ACTIVE_COLOR):
            edge_anims = []
            for i in range(len(path) - 1):
                u, v = path[i], path[i + 1]
                key = (u, v) if (u, v) in g.edges else (v, u)
                edge_anims.append(
                    g.edges[key].animate.set_color(color).set_stroke(width=9)
                )
            self.play(*edge_anims, run_time=0.7)
            for v in path:
                self.play(
                    Indicate(g.vertices[v], color=color, scale_factor=1.25),
                    run_time=0.25,
                )

        push_path(["s", "a", "c", "t"])
        push_path(["s", "b", "d", "t"])
        push_path(["s", "a", "d", "t"])

        flow_panel = VGroup(
            Text("Flow pushed = 3", font_size=28, color=ACTIVE_COLOR, weight="BOLD"),
            Text("No more augmenting paths", font_size=22, color=MUTED_COLOR),
        ).arrange(DOWN, buff=0.15)
        flow_panel.to_corner(UP + RIGHT).shift(DOWN * 1.0 + LEFT * 0.4)
        self.play(FadeIn(flow_panel), run_time=0.8)
        self.wait(1.3)

        # ---- 4. The min s-t cut becomes visible -------------------------
        cut_line = DashedLine(
            start=[-0.8,  3.0, 0],
            end=[-0.8, -3.0, 0],
            dash_length=0.2,
            color=ALERT_COLOR,
            stroke_width=6,
        )
        cut_label = Text(
            "min s-t cut  =  { (a,c), (a,d), (b,d), (b,c) ... saturated edges }",
            font_size=22,
            color=ALERT_COLOR,
        ).to_edge(DOWN, buff=0.55)
        self.play(Create(cut_line), FadeIn(cut_label), run_time=1.2)
        self.wait(2.2)

        self.play(
            FadeOut(g),
            FadeOut(s_label),
            FadeOut(t_label),
            FadeOut(cut_line),
            FadeOut(cut_label),
            FadeOut(flow_panel),
            run_time=0.9,
        )

        # ---- 5. Cost of going "global" ----------------------------------
        global_title = Text(
            "To find the GLOBAL min-cut :",
            font_size=32,
            color=ACTIVE_COLOR,
            weight="BOLD",
        )
        steps = VGroup(
            Text(
                "1. Fix any vertex v0  ->  pin it as the source.",
                font_size=26,
                color=TEXT_COLOR,
            ),
            Text(
                "2. Run max-flow to every other vertex as sink.",
                font_size=26,
                color=TEXT_COLOR,
            ),
            Text(
                "3. Return the minimum flow seen.",
                font_size=26,
                color=TEXT_COLOR,
            ),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)

        block = VGroup(global_title, steps).arrange(
            DOWN, aligned_edge=LEFT, buff=0.5
        )
        block.next_to(title, DOWN, buff=0.8).shift(LEFT * 1.0)
        for m in [global_title, *steps]:
            self.play(FadeIn(m, shift=RIGHT * 0.3), run_time=0.9)
            self.wait(0.25)

        complexity = VGroup(
            MathTex(
                r"T(n, m) \;=\; (n - 1) \cdot \mathcal{O}(n \cdot m^{2})",
                font_size=44,
                color=MATH_COLOR,
            ),
            Text(
                "For dense graphs  ~  O(n^4)",
                font_size=26,
                color=ALERT_COLOR,
            ),
        ).arrange(DOWN, buff=0.4)
        complexity.next_to(block, DOWN, buff=0.8)
        self.play(Write(complexity[0]), run_time=1.6)
        self.play(FadeIn(complexity[1]), run_time=0.8)
        self.wait(1.2)

        verdict = Text(
            "Much better than brute force - but still heavy for large graphs.",
            font_size=26,
            color=ALERT_COLOR,
        ).to_edge(DOWN, buff=0.55)
        self.play(FadeIn(verdict), run_time=1.0)
        self.wait(2.8)

        fade_everything(self)
