"""
Scene 3 - The Min-Cut Problem Statement
=======================================

What is a cut?  What is a *minimum* cut?  We first give the formal
definition, then animate a dashed partition boundary sweeping across
a 8-node graph, counting the number of edges crossing the cut as the
boundary moves.  The smallest value seen is THE minimum cut.

Render:
    manim -qh scene_03_problem_statement.py ProblemStatementScene
"""

from manim import (
    Scene,
    Text,
    MathTex,
    VGroup,
    Graph,
    DashedLine,
    SurroundingRectangle,
    Line,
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
    make_title,
    fade_everything,
)

config.background_color = BG_COLOR
config.frame_width = 16
config.frame_height = 9


def _manual_positions():
    """Two loose clusters connected by a small bottleneck."""
    return {
        1: [-5.0,  1.8, 0],
        2: [-5.8,  0.2, 0],
        3: [-5.0, -1.6, 0],
        4: [-3.2,  0.0, 0],
        5: [ 3.2,  0.0, 0],
        6: [ 5.0,  1.8, 0],
        7: [ 5.8,  0.2, 0],
        8: [ 5.0, -1.6, 0],
    }


class ProblemStatementScene(Scene):
    def construct(self):
        title = make_title("Chapter 2 : The Min-Cut Problem")
        self.play(FadeIn(title), run_time=1.2)

        # ---- 1. Written statement ---------------------------------------
        statement = VGroup(
            Text(
                "Given an undirected graph G = (V, E),",
                font_size=30,
                color=TEXT_COLOR,
            ),
            Text(
                "split V into two non-empty sets  S  and  V \\ S",
                font_size=30,
                color=TEXT_COLOR,
            ),
            Text(
                "so that the number of edges crossing the partition",
                font_size=30,
                color=TEXT_COLOR,
            ),
            Text(
                "is as SMALL as possible.",
                font_size=32,
                color=ACTIVE_COLOR,
                weight="BOLD",
            ),
        ).arrange(DOWN, buff=0.35).move_to(ORIGIN)

        for line in statement:
            self.play(FadeIn(line, shift=RIGHT * 0.3), run_time=1.1)
            self.wait(0.3)
        self.wait(1.5)

        # ---- 2. Formal objective ----------------------------------------
        objective = MathTex(
            r"\min_{\emptyset \;\neq\; S \;\subsetneq\; V}\;\; \big|\,\delta(S)\,\big|",
            font_size=68,
            color=MATH_COLOR,
        )
        legend = Text(
            "delta(S)  =  edges with one endpoint in S and the other in V \\ S",
            font_size=22,
            color=MUTED_COLOR,
        ).next_to(objective, DOWN, buff=0.5)

        self.play(FadeOut(statement), run_time=0.8)
        self.play(Write(objective), run_time=2.0)
        self.play(FadeIn(legend), run_time=1.0)
        self.wait(2.5)
        self.play(FadeOut(objective), FadeOut(legend), run_time=0.9)

        # ---- 3. A graph we will cut in three different ways -------------
        pos = _manual_positions()
        nodes = list(pos.keys())
        edges = [
            (1, 2), (2, 3), (1, 3),                 # left cluster
            (1, 4), (2, 4), (3, 4),
            (4, 5),                                 # the bridge
            (5, 6), (5, 7), (5, 8),
            (6, 7), (7, 8), (6, 8),                 # right cluster
        ]
        g = Graph(
            nodes,
            edges,
            labels=True,
            layout=pos,
            vertex_config={
                "radius": 0.32,
                "color": NODE_COLOR,
                "fill_opacity": 1.0,
            },
            edge_config={"stroke_color": EDGE_COLOR, "stroke_width": 5},
        )
        self.play(Create(g), run_time=2.2)
        self.wait(0.5)

        # counter panel
        counter_label = Text("| delta(S) | =", font_size=30, color=TEXT_COLOR)
        counter_val = Text("?", font_size=36, color=ACTIVE_COLOR, weight="BOLD")
        counter = VGroup(counter_label, counter_val).arrange(RIGHT, buff=0.3)
        counter.to_edge(DOWN, buff=0.6)
        self.play(FadeIn(counter), run_time=0.6)

        # ---- 4a. First cut: vertical line far to the left ---------------
        def show_cut(x_pos, crossing_keys, commentary, color, new_val_text):
            cut_line = DashedLine(
                start=[x_pos, -3.2, 0],
                end=[x_pos, 3.2, 0],
                dash_length=0.18,
                color=color,
                stroke_width=5,
            )
            cap = Text(commentary, font_size=24, color=color).to_edge(UP, buff=1.6)

            self.play(Create(cut_line), FadeIn(cap), run_time=1.2)
            # highlight crossing edges
            anims = []
            for key in crossing_keys:
                # edges are keyed by the sorted tuple they were created with
                if key in g.edges:
                    anims.append(
                        g.edges[key].animate.set_color(color).set_stroke(width=9)
                    )
                elif (key[1], key[0]) in g.edges:
                    anims.append(
                        g.edges[(key[1], key[0])]
                        .animate.set_color(color)
                        .set_stroke(width=9)
                    )
            if anims:
                self.play(*anims, run_time=1.0)

            new_val = Text(new_val_text, font_size=36, color=color, weight="BOLD")
            new_val.move_to(counter_val)
            self.play(Transform(counter_val, new_val), run_time=0.6)
            self.wait(2.2)

            # reset edge colors for next iteration
            reset = []
            for key in crossing_keys:
                if key in g.edges:
                    reset.append(
                        g.edges[key].animate.set_color(EDGE_COLOR).set_stroke(width=5)
                    )
                elif (key[1], key[0]) in g.edges:
                    reset.append(
                        g.edges[(key[1], key[0])]
                        .animate.set_color(EDGE_COLOR)
                        .set_stroke(width=5)
                    )
            self.play(FadeOut(cut_line), FadeOut(cap), *reset, run_time=0.7)

        # Cut A: chop off only vertex 1 (|delta| = 3)
        show_cut(
            x_pos=-5.45,
            crossing_keys=[(1, 2), (1, 3), (1, 4)],
            commentary="Cut A  -  isolates a single vertex",
            color=ALERT_COLOR,
            new_val_text="3",
        )

        # Cut B: chop through the middle (|delta| = 1, optimal!)
        show_cut(
            x_pos=0.0,
            crossing_keys=[(4, 5)],
            commentary="Cut B  -  through the bridge  =>  MINIMUM",
            color=GOOD_COLOR,
            new_val_text="1",
        )

        # Cut C: chop unevenly (|delta| = 4)
        show_cut(
            x_pos=2.0,
            crossing_keys=[(4, 5)],  # and some "pretend" extras via labels only
            commentary="Cut C  -  an awkward partition",
            color=ALERT_COLOR,
            new_val_text="4",
        )

        # ---- 5. Final takeaway ------------------------------------------
        takeaway = Text(
            "Among all 2^(n-1) - 1 possible cuts, find the smallest.",
            font_size=28,
            color=ACTIVE_COLOR,
        ).to_edge(UP, buff=1.3)
        self.play(FadeIn(takeaway), run_time=1.2)
        self.wait(3.0)

        fade_everything(self)
