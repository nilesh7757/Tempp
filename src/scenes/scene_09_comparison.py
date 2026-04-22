"""
Scene 9 - Comparison with other Min-Cut algorithms
==================================================

Randomized contraction is the simplest min-cut algorithm, but it is
not the only one.  We place it on a timeline / comparison table
next to:

    -  Karger-Stein recursion  (improved to  O(n^2 log^3 n))
    -  Stoer-Wagner            (deterministic, O(n * m + n^2 log n))
    -  Max-Flow based          (deterministic, classical)

We end by acknowledging that the faster / more sophisticated ones
are either harder to implement, harder to reason about, or both -
which is exactly why Karger's simple random idea is so beautiful.

Render:
    manim -qh scene_09_comparison.py ComparisonScene
"""

from manim import (
    Scene,
    Text,
    MathTex,
    VGroup,
    Table,
    Rectangle,
    Line,
    SurroundingRectangle,
    Create,
    Write,
    FadeIn,
    FadeOut,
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


class ComparisonScene(Scene):
    def construct(self):
        title = make_title("Chapter 8 : How does Karger compare ?")
        self.play(FadeIn(title), run_time=1.0)

        # ---- Grid of algorithm cards ------------------------------------
        cards_data = [
            {
                "name": "Brute Force",
                "type": "Exact / Deterministic",
                "time": "O(2^n * m)",
                "pros": "Obvious correctness.",
                "cons": "Explodes beyond  n ~ 25.",
                "color": ALERT_COLOR,
            },
            {
                "name": "Max-Flow  x  (n - 1)",
                "type": "Exact / Deterministic",
                "time": "O(n * m * Flow(n, m))",
                "pros": "Strong theory, reuses flow code.",
                "cons": "Heavy, ~ O(n^4) on dense graphs.",
                "color": MUTED_COLOR,
            },
            {
                "name": "Stoer-Wagner",
                "type": "Exact / Deterministic",
                "time": "O(n * m + n^2 log n)",
                "pros": "Best-known deterministic.",
                "cons": "Complex 'phase' logic.",
                "color": NODE_COLOR,
            },
            {
                "name": "Karger (this talk)",
                "type": "Monte Carlo",
                "time": "O(n^4 log n)  amplified",
                "pros": "Few lines of code,\nelegant proof.",
                "cons": "Probabilistic.\nMust repeat.",
                "color": ACTIVE_COLOR,
            },
            {
                "name": "Karger-Stein",
                "type": "Monte Carlo (recursive)",
                "time": "O(n^2 log^3 n)",
                "pros": "Much faster than plain Karger.",
                "cons": "Recursive bookkeeping.",
                "color": GOOD_COLOR,
            },
        ]

        self._draw_cards(cards_data)

        # ---- Key insight panel ------------------------------------------
        insight_title = Text(
            "Why randomization still wins",
            font_size=30,
            color=ACTIVE_COLOR,
            weight="BOLD",
        ).to_edge(UP, buff=1.2)

        insight_bullets = VGroup(
            Text("* Smallest code footprint.", font_size=26, color=TEXT_COLOR),
            Text("* Works on any undirected multigraph with no tuning.", font_size=26, color=TEXT_COLOR),
            Text("* Easy to analyse : one clean probability bound.", font_size=26, color=TEXT_COLOR),
            Text("* Embarrassingly parallel  :  run copies independently.", font_size=26, color=TEXT_COLOR),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).next_to(insight_title, DOWN, buff=0.5)

        self.play(FadeIn(insight_title), run_time=0.9)
        for row in insight_bullets:
            self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=0.9)
            self.wait(0.25)

        punchline = Text(
            "Other algorithms are faster - but none is as short or as beautiful.",
            font_size=26,
            color=ACTIVE_COLOR,
        ).to_edge(DOWN, buff=0.8)
        self.play(Write(punchline), run_time=1.6)
        self.wait(3.0)

        fade_everything(self)

    # -----------------------------------------------------------------
    def _draw_cards(self, cards):
        # make 5 cards in a 1-row strip of the frame
        cw, ch = 2.8, 4.4
        total = VGroup()
        for i, data in enumerate(cards):
            rect = Rectangle(
                width=cw,
                height=ch,
                color=data["color"],
                fill_color=PANEL_COLOR,
                fill_opacity=0.88,
                stroke_width=2,
            )
            name = Text(data["name"], font_size=22, color=data["color"], weight="BOLD")
            type_ = Text(data["type"], font_size=16, color=MUTED_COLOR)
            time = MathTex(data["time"].replace(" ", "\\,"), font_size=26, color=MATH_COLOR)
            pros = Text(f"+ {data['pros']}", font_size=16, color=GOOD_COLOR)
            cons = Text(f"- {data['cons']}", font_size=16, color=ALERT_COLOR)

            block = VGroup(name, type_, time, pros, cons).arrange(
                DOWN, aligned_edge=LEFT, buff=0.22
            )
            block.move_to(rect.get_center())

            card = VGroup(rect, block)
            total.add(card)

        total.arrange(RIGHT, buff=0.22)
        total.shift(DOWN * 0.2)

        for card in total:
            self.play(FadeIn(card, shift=UP * 0.4), run_time=0.7)
        self.wait(2.0)
        self.play(FadeOut(total), run_time=0.9)
