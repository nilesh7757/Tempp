"""
Scene 8 - Success Probability & Optimality
==========================================

Why does Karger actually work?  We walk through the classic proof:

    1.  At any step with k super-nodes, P(keeping a specific min-cut
        edge alive) >= 1 - 2/k.
    2.  Multiply through the n - 2 contractions to get a telescoping
        product whose value is exactly  2 / (n * (n - 1)).
    3.  Run the algorithm  n^2 * ln(n)  times and take the minimum.
        Probability of MISSING the min-cut all those times becomes
        negligible.

This whole scene is pure math animation - no graphs.

Render:
    manim -qh scene_08_probability.py ProbabilityScene
"""

from manim import (
    Scene,
    Text,
    MathTex,
    VGroup,
    SurroundingRectangle,
    Line,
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


class ProbabilityScene(Scene):
    def construct(self):
        title = make_title("Chapter 7 : Success Probability")
        self.play(FadeIn(title), run_time=1.0)

        # ---- Step 1 : one-step bound ------------------------------------
        step1_hdr = Text(
            "Step 1  -  One contraction at a time",
            font_size=30,
            color=ACTIVE_COLOR,
            weight="BOLD",
        ).to_edge(UP, buff=1.3)
        step1_body = VGroup(
            Text(
                "Fix any minimum cut of size  k.",
                font_size=24, color=TEXT_COLOR,
            ),
            Text(
                "With i super-nodes left, the graph has  >=  k * i / 2  edges.",
                font_size=24, color=TEXT_COLOR,
            ),
            Text(
                "So probability of picking a min-cut edge  <=  2 / i.",
                font_size=24, color=TEXT_COLOR,
            ),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(step1_hdr, DOWN, buff=0.4)

        bound = MathTex(
            r"\Pr[\text{min-cut survives step with } i \text{ nodes}] "
            r"\;\ge\; 1 \;-\; \tfrac{2}{i}",
            font_size=38,
            color=MATH_COLOR,
        ).next_to(step1_body, DOWN, buff=0.6)

        self.play(FadeIn(step1_hdr), run_time=0.8)
        for row in step1_body:
            self.play(FadeIn(row, shift=RIGHT * 0.2), run_time=0.9)
            self.wait(0.3)
        self.play(Write(bound), run_time=1.6)
        self.wait(2.0)

        self.play(
            FadeOut(step1_hdr),
            FadeOut(step1_body),
            FadeOut(bound),
            run_time=0.8,
        )

        # ---- Step 2 : the telescoping product ---------------------------
        step2_hdr = Text(
            "Step 2  -  Multiply through all  n - 2  contractions",
            font_size=28,
            color=ACTIVE_COLOR,
            weight="BOLD",
        ).to_edge(UP, buff=1.3)
        self.play(FadeIn(step2_hdr), run_time=0.8)

        product = MathTex(
            r"\Pr[\text{success}] \;\ge\; "
            r"\prod_{i=3}^{n}\!\left(1 - \tfrac{2}{i}\right)",
            font_size=46,
            color=MATH_COLOR,
        ).shift(UP * 0.8)
        self.play(Write(product), run_time=1.8)
        self.wait(1.0)

        rewrite = MathTex(
            r"=\;\; \prod_{i=3}^{n} \tfrac{i-2}{i}",
            font_size=46,
            color=MATH_COLOR,
        ).next_to(product, DOWN, buff=0.5)
        self.play(Write(rewrite), run_time=1.6)
        self.wait(0.8)

        expand = MathTex(
            r"=\;\; \tfrac{1}{3}\cdot\tfrac{2}{4}\cdot\tfrac{3}{5}\cdots\tfrac{n-3}{n-1}\cdot\tfrac{n-2}{n}",
            font_size=40,
            color=MATH_COLOR,
        ).next_to(rewrite, DOWN, buff=0.4)
        self.play(Write(expand), run_time=2.0)
        self.wait(1.2)

        cancel_text = Text(
            "The numerators and denominators cascade - most of them cancel.",
            font_size=22,
            color=MUTED_COLOR,
        ).next_to(expand, DOWN, buff=0.4)
        self.play(FadeIn(cancel_text), run_time=1.0)
        self.wait(1.5)

        final = MathTex(
            r"\Pr[\text{success}] \;\ge\; \frac{2}{\,n\,(n - 1)\,}",
            font_size=58,
            color=GOOD_COLOR,
        ).to_edge(DOWN, buff=1.1)
        box = SurroundingRectangle(final, color=GOOD_COLOR, buff=0.25, corner_radius=0.15)
        self.play(Write(final), Create(box), run_time=1.8)
        self.wait(2.5)

        self.play(
            FadeOut(step2_hdr),
            FadeOut(product),
            FadeOut(rewrite),
            FadeOut(expand),
            FadeOut(cancel_text),
            FadeOut(final),
            FadeOut(box),
            run_time=0.9,
        )

        # ---- Step 3 : amplification -------------------------------------
        step3_hdr = Text(
            "Step 3  -  Repeat and amplify",
            font_size=30,
            color=ACTIVE_COLOR,
            weight="BOLD",
        ).to_edge(UP, buff=1.3)
        self.play(FadeIn(step3_hdr), run_time=0.7)

        tiny = Text(
            "A single run succeeds with probability only ~ 1 / n^2.",
            font_size=26,
            color=ALERT_COLOR,
        ).next_to(step3_hdr, DOWN, buff=0.5)

        repeat_idea = Text(
            "Run Karger independently  N  times, keep the smallest cut found.",
            font_size=26,
            color=TEXT_COLOR,
        ).next_to(tiny, DOWN, buff=0.35)

        repeat_math = MathTex(
            r"\Pr[\text{all } N \text{ runs fail}] \;\le\; \left(1 - \tfrac{2}{n(n-1)}\right)^{N}",
            font_size=38,
            color=MATH_COLOR,
        ).next_to(repeat_idea, DOWN, buff=0.5)

        self.play(FadeIn(tiny), run_time=0.8)
        self.play(FadeIn(repeat_idea), run_time=0.9)
        self.play(Write(repeat_math), run_time=1.6)
        self.wait(1.4)

        pick_n = MathTex(
            r"N \;=\; \tfrac{1}{2}\, n\,(n - 1) \, \ln n",
            font_size=42,
            color=ACTIVE_COLOR,
        ).next_to(repeat_math, DOWN, buff=0.5)
        self.play(Write(pick_n), run_time=1.4)
        self.wait(0.9)

        success = MathTex(
            r"\Pr[\text{some run succeeds}] \;\ge\; 1 \;-\; \tfrac{1}{n}",
            font_size=44,
            color=GOOD_COLOR,
        ).to_edge(DOWN, buff=0.8)
        self.play(Write(success), run_time=1.6)
        self.wait(2.2)

        self.play(
            FadeOut(step3_hdr),
            FadeOut(tiny),
            FadeOut(repeat_idea),
            FadeOut(repeat_math),
            FadeOut(pick_n),
            FadeOut(success),
            run_time=0.9,
        )

        # ---- Complexity summary -----------------------------------------
        summary_hdr = Text(
            "Total running time",
            font_size=32,
            color=ACTIVE_COLOR,
            weight="BOLD",
        ).to_edge(UP, buff=1.3)
        self.play(FadeIn(summary_hdr), run_time=0.7)

        per_run = MathTex(
            r"\text{One contraction run} \;=\; \mathcal{O}(n^{2})",
            font_size=38,
            color=MATH_COLOR,
        ).shift(UP * 0.8)
        total = MathTex(
            r"\text{Amplified algorithm} \;=\; \mathcal{O}\big(n^{4}\, \log n\big)",
            font_size=44,
            color=MATH_COLOR,
        ).next_to(per_run, DOWN, buff=0.6)

        self.play(Write(per_run), run_time=1.2)
        self.play(Write(total), run_time=1.4)
        self.wait(1.6)

        verdict = Text(
            "Polynomial, elegant, and purely combinatorial.",
            font_size=28,
            color=GOOD_COLOR,
        ).to_edge(DOWN, buff=0.7)
        self.play(FadeIn(verdict), run_time=1.0)
        self.wait(3.0)

        fade_everything(self)
