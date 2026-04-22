"""
Scene 1 - Group Introduction
============================

Opening card for the Randomized Min-Cut animation.  Introduces the
course, the team members, and the faculty guide, then fades into a
teaser graph that gets split by an invisible cut.

Render:
    manim -qh scene_01_intro.py IntroScene
"""

from manim import (
    Scene,
    Text,
    VGroup,
    Line,
    Graph,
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
    TEXT_COLOR,
    MUTED_COLOR,
    fade_everything,
)

config.background_color = BG_COLOR
config.frame_width = 16
config.frame_height = 9


class IntroScene(Scene):
    def construct(self):
        # ---- 1. Course banner -------------------------------------------
        course = Text(
            "IT584 - Approximation Algorithms",
            color=NODE_COLOR,
            font_size=52,
            weight="BOLD",
        )
        project = Text(
            "Randomized Min-Cut : A Visual Story",
            color=TEXT_COLOR,
            font_size=38,
        )
        rule = Line(LEFT * 5, RIGHT * 5, color=ACTIVE_COLOR, stroke_width=2)
        banner = VGroup(course, rule, project).arrange(DOWN, buff=0.4)

        self.play(FadeIn(banner, shift=UP), run_time=2.5)
        self.wait(2.0)
        self.play(banner.animate.scale(0.7).to_edge(UP, buff=0.6), run_time=1.5)

        # ---- 2. Presenters ----------------------------------------------
        presented_by = Text(
            "Presented by",
            color=MUTED_COLOR,
            font_size=28,
        )
        student_1 = Text(
            "Nilesh Mori   |   202301473",
            color=TEXT_COLOR,
            font_size=32,
        )
        student_2 = Text(
            "Harsh Maheriya   |   202301470",
            color=TEXT_COLOR,
            font_size=32,
        )
        guide_label = Text(
            "Under the guidance of",
            color=MUTED_COLOR,
            font_size=28,
        )
        guide = Text(
            "Prof. Rachit Chaya",
            color=ACTIVE_COLOR,
            font_size=34,
            weight="BOLD",
        )

        credits = VGroup(
            presented_by,
            student_1,
            student_2,
            guide_label,
            guide,
        ).arrange(DOWN, buff=0.35)
        credits.move_to(ORIGIN)

        self.play(FadeIn(presented_by), run_time=1.2)
        self.play(FadeIn(student_1, shift=RIGHT * 0.3), run_time=1.0)
        self.play(FadeIn(student_2, shift=RIGHT * 0.3), run_time=1.0)
        self.wait(0.5)
        self.play(FadeIn(guide_label), run_time=1.0)
        self.play(FadeIn(guide, scale=1.15), run_time=1.2)
        self.wait(3.0)

        # ---- 3. Teaser - a tiny graph getting split ---------------------
        self.play(FadeOut(credits), run_time=1.0)

        teaser_title = Text(
            "What if you could split a network... optimally?",
            color=TEXT_COLOR,
            font_size=30,
        ).to_edge(UP, buff=2.0)
        self.play(Write(teaser_title), run_time=2.0)

        nodes = [1, 2, 3, 4, 5, 6]
        edges = [
            (1, 2), (2, 3), (1, 3),        # left triangle
            (4, 5), (5, 6), (4, 6),        # right triangle
            (3, 4),                        # the bridge
        ]
        g = Graph(
            nodes,
            edges,
            labels=True,
            layout="kamada_kawai",
            vertex_config={
                "radius": 0.32,
                "color": NODE_COLOR,
                "fill_opacity": 1.0,
            },
            edge_config={"stroke_color": EDGE_COLOR, "stroke_width": 5},
        ).scale(1.6)
        g.shift(DOWN * 0.5)

        self.play(Create(g), run_time=2.5)
        self.wait(1.0)

        # highlight the bridge edge in red - this is the min-cut
        bridge = g.edges[(3, 4)]
        self.play(bridge.animate.set_color(ALERT_COLOR).set_stroke(width=9))
        self.play(Indicate(bridge, color=ALERT_COLOR, scale_factor=1.3), run_time=1.5)

        caption = Text(
            "This edge is the bottleneck - find it with randomness.",
            color=ALERT_COLOR,
            font_size=26,
        ).to_edge(DOWN, buff=0.8)
        self.play(FadeIn(caption), run_time=1.2)
        self.wait(3.5)

        # cleanup
        fade_everything(self)
        self.wait(0.5)
