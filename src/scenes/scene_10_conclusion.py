"""
Scene 10 - Conclusion  :  Can we do it ?
========================================

Final scene.  We revisit the question we started with -

    "Can we find the global min-cut efficiently ?"

and answer with a clean summary plus an outlook slide.

Render:
    manim -qh scene_10_conclusion.py ConclusionScene
"""

from manim import (
    Scene,
    Text,
    MathTex,
    VGroup,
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
    make_title,
    fade_everything,
)

config.background_color = BG_COLOR
config.frame_width = 16
config.frame_height = 9


class ConclusionScene(Scene):
    def construct(self):
        title = make_title("Chapter 9 : Conclusion")
        self.play(FadeIn(title), run_time=1.0)

        # ---- 1. The returning question ----------------------------------
        question = Text(
            "So ... can we compute the global min-cut efficiently ?",
            font_size=34,
            color=TEXT_COLOR,
        )
        question.move_to(UP * 1.8)
        self.play(FadeIn(question), run_time=1.2)
        self.wait(1.2)

        answer = Text(
            "YES",
            font_size=110,
            color=GOOD_COLOR,
            weight="BOLD",
        )
        answer_box = SurroundingRectangle(
            answer, color=GOOD_COLOR, buff=0.35, corner_radius=0.2
        )
        ans_group = VGroup(answer_box, answer)
        ans_group.move_to(ORIGIN)
        self.play(FadeIn(ans_group, scale=0.6), run_time=1.2)
        self.wait(1.2)

        caveat = Text(
            "...using randomness, a simple loop, and a clever analysis.",
            font_size=26,
            color=MUTED_COLOR,
        ).next_to(ans_group, DOWN, buff=0.6)
        self.play(FadeIn(caveat), run_time=1.0)
        self.wait(2.0)

        self.play(
            FadeOut(question),
            FadeOut(ans_group),
            FadeOut(caveat),
            run_time=0.8,
        )

        # ---- 2. What we covered -----------------------------------------
        hdr = Text(
            "What we covered today",
            font_size=32,
            color=ACTIVE_COLOR,
            weight="BOLD",
        ).to_edge(UP, buff=1.3)

        bullets = VGroup(
            Text("- Graphs, edges and the min-cut problem.", font_size=26, color=TEXT_COLOR),
            Text("- Brute force  :  correct but exponential.", font_size=26, color=TEXT_COLOR),
            Text("- Max-Flow / Min-Cut  :  solid but heavy.", font_size=26, color=TEXT_COLOR),
            Text("- Karger's contraction  :  fast, simple, random.", font_size=26, color=ACTIVE_COLOR, weight="BOLD"),
            Text("- Best / worst / medium case behaviour.", font_size=26, color=TEXT_COLOR),
            Text("- Telescoping proof  ->  1 / n^2 success probability.", font_size=26, color=TEXT_COLOR),
            Text("- Amplification and comparison with Karger-Stein, Stoer-Wagner.", font_size=26, color=TEXT_COLOR),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(hdr, DOWN, buff=0.5)

        self.play(FadeIn(hdr), run_time=0.9)
        for b in bullets:
            self.play(FadeIn(b, shift=RIGHT * 0.25), run_time=0.75)
            self.wait(0.1)
        self.wait(1.5)

        self.play(FadeOut(hdr), FadeOut(bullets), run_time=0.9)

        # ---- 3. Take-away slide -----------------------------------------
        takeaway_hdr = Text(
            "Take-away",
            font_size=34,
            color=ACTIVE_COLOR,
            weight="BOLD",
        ).to_edge(UP, buff=1.3)

        line1 = Text(
            "Randomness turns a hopeless problem into a friendly one.",
            font_size=28,
            color=TEXT_COLOR,
        )
        line2 = Text(
            "Repeat a weak random algorithm  ->  strong guarantee.",
            font_size=28,
            color=TEXT_COLOR,
        )
        line3 = MathTex(
            r"\underbrace{\tfrac{1}{n^2}}_{\text{weak}} \;\;\xrightarrow{\text{repeat}\; n^2\!\ln n\;\text{times}}\;\; "
            r"\underbrace{1 - \tfrac{1}{n}}_{\text{strong}}",
            font_size=46,
            color=MATH_COLOR,
        )
        line4 = Text(
            "This pattern shows up everywhere in approximation theory.",
            font_size=26,
            color=MUTED_COLOR,
        )

        grp = VGroup(line1, line2, line3, line4).arrange(DOWN, buff=0.5)
        grp.next_to(takeaway_hdr, DOWN, buff=0.5)

        self.play(FadeIn(takeaway_hdr), run_time=0.8)
        self.play(FadeIn(line1), run_time=1.0)
        self.play(FadeIn(line2), run_time=1.0)
        self.play(Write(line3), run_time=1.6)
        self.play(FadeIn(line4), run_time=1.0)
        self.wait(2.5)

        self.play(
            FadeOut(takeaway_hdr),
            FadeOut(grp),
            run_time=0.8,
        )

        # ---- 4. Closing credits -----------------------------------------
        thank_you = Text("Thank you !", font_size=78, color=ACTIVE_COLOR, weight="BOLD")
        names = VGroup(
            Text("Nilesh Mori (202301473)", font_size=28, color=TEXT_COLOR),
            Text("Harsh Maheriya (202301470)", font_size=28, color=TEXT_COLOR),
            Text("Guided by Prof. Rachit Chaya", font_size=26, color=MUTED_COLOR),
        ).arrange(DOWN, buff=0.25)
        closing = VGroup(thank_you, names).arrange(DOWN, buff=0.7)
        closing.move_to(ORIGIN)
        self.play(FadeIn(thank_you, scale=0.8), run_time=1.2)
        self.play(FadeIn(names, shift=UP * 0.3), run_time=1.0)
        self.wait(4.0)

        fade_everything(self)
