"""
Scene 7 - Best / Worst / Medium cases for Karger
================================================

Why a single run of Karger is "good on average" but not guaranteed.
We show three structural families and intuitively reason why the
probability of the algorithm returning the true min-cut changes so
much with graph shape.

    Best case    :   Dumbbell graph      (two cliques + 1 bridge)
    Worst case   :   Cycle graph         (every edge *is* a min-cut)
    Medium case  :   Sparse random graph (average connectivity)

We also drop in two more mini-examples (a barbell and a 5-cycle) so
that we cover the "2 - 3 examples per case" requirement from the
brief.

Render:
    manim -qh scene_07_cases.py CasesScene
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
    PANEL_COLOR,
    make_title,
    fade_everything,
)

config.background_color = BG_COLOR
config.frame_width = 16
config.frame_height = 9


# ---------------------------------------------------------------------------
# helper builders
# ---------------------------------------------------------------------------
def clique_positions(center, radius, count, start_angle=0):
    import math
    cx, cy = center
    pts = {}
    for i in range(count):
        theta = start_angle + 2 * math.pi * i / count
        pts[i] = [cx + radius * math.cos(theta), cy + radius * math.sin(theta), 0]
    return pts


def cycle_positions(count, radius=3.0, y_shift=-0.3):
    import math
    return {
        i + 1: [
            radius * math.cos(2 * math.pi * i / count + math.pi / 2),
            radius * math.sin(2 * math.pi * i / count + math.pi / 2) + y_shift,
            0,
        ]
        for i in range(count)
    }


# ---------------------------------------------------------------------------
# scene
# ---------------------------------------------------------------------------
class CasesScene(Scene):
    def construct(self):
        title = make_title("Chapter 6 : Best / Worst / Medium Cases")
        self.play(FadeIn(title), run_time=1.0)

        # =============================================================
        # BEST CASE  -  dumbbell
        # =============================================================
        self._sub_header(
            "BEST case  :  Dumbbell graph",
            color=GOOD_COLOR,
            explanation=(
                "Two dense cliques joined by ONE bridge.\n"
                "Most edges live inside a clique, so a random pick"
                " almost never touches the bridge."
            ),
        )

        self._show_dumbbell()

        # =============================================================
        # BEST #2 - barbell (smaller example)
        # =============================================================
        self._sub_header(
            "BEST case  (another example)  :  Small Barbell",
            color=GOOD_COLOR,
            explanation=(
                "Two triangles connected by a single edge.\n"
                "Bridge has weight 1 vs. 6 internal edges."
            ),
        )
        self._show_barbell()

        # =============================================================
        # WORST CASE  -  cycle
        # =============================================================
        self._sub_header(
            "WORST case  :  Cycle graph  C_n",
            color=ALERT_COLOR,
            explanation=(
                "Every pair of adjacent cycle edges is a valid min-cut.\n"
                "Any random pick is equally likely to be disastrous."
            ),
        )
        self._show_cycle(8)

        # =============================================================
        # WORST #2 - 5-cycle (smaller companion)
        # =============================================================
        self._sub_header(
            "WORST case  (smaller example)  :  5-cycle",
            color=ALERT_COLOR,
            explanation=(
                "All 5 edges are symmetrically critical.\n"
                "Uniform probability makes each pick 'dangerous'."
            ),
        )
        self._show_cycle(5)

        # =============================================================
        # MEDIUM CASE  -  sparse random
        # =============================================================
        self._sub_header(
            "MEDIUM case  :  Sparse random graph",
            color=ACTIVE_COLOR,
            explanation=(
                "Average connectivity - neither a bottleneck nor a cycle.\n"
                "Success probability sits between the two extremes."
            ),
        )
        self._show_medium()

        # =============================================================
        # SUMMARY NUMBERS
        # =============================================================
        self._summary_panel()

        fade_everything(self)

    # -----------------------------------------------------------------
    # helpers
    # -----------------------------------------------------------------
    def _sub_header(self, text, color, explanation):
        header = Text(text, font_size=34, color=color, weight="BOLD")
        header.to_edge(UP, buff=1.4)
        expl = VGroup(
            *[
                Text(line, font_size=22, color=TEXT_COLOR)
                for line in explanation.split("\n")
            ]
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        expl.next_to(header, DOWN, buff=0.3)

        self.play(FadeIn(header), run_time=0.8)
        self.play(FadeIn(expl, shift=RIGHT * 0.2), run_time=1.0)
        self.wait(1.1)
        self._header = header
        self._expl = expl
        self._header_color = color

    def _clear_sub(self, extras=()):
        self.play(
            FadeOut(self._header),
            FadeOut(self._expl),
            *[FadeOut(x) for x in extras],
            run_time=0.8,
        )

    def _show_dumbbell(self):
        left_nodes = list(range(1, 6))      # 1..5
        right_nodes = list(range(6, 11))    # 6..10
        nodes = left_nodes + right_nodes

        left = clique_positions((-4.0, -0.5), 1.4, 5, start_angle=0.6)
        right = clique_positions((4.0, -0.5), 1.4, 5, start_angle=3.7)
        pos = {}
        for i, v in enumerate(left_nodes):
            pos[v] = left[i]
        for i, v in enumerate(right_nodes):
            pos[v] = right[i]

        edges = []
        # left clique K5
        for i in range(len(left_nodes)):
            for j in range(i + 1, len(left_nodes)):
                edges.append((left_nodes[i], left_nodes[j]))
        # right clique K5
        for i in range(len(right_nodes)):
            for j in range(i + 1, len(right_nodes)):
                edges.append((right_nodes[i], right_nodes[j]))
        # bridge
        edges.append((5, 6))

        g = Graph(
            nodes, edges,
            labels=True,
            layout=pos,
            vertex_config={
                "radius": 0.28, "color": NODE_COLOR, "fill_opacity": 1.0,
            },
            edge_config={"stroke_color": EDGE_COLOR, "stroke_width": 3},
        )
        # color the bridge
        g.edges[(5, 6)].set_color(ACTIVE_COLOR).set_stroke(width=7)

        self.play(Create(g), run_time=2.0)
        self.wait(0.5)

        caption = MathTex(
            r"\Pr[\text{Karger returns min-cut}] \;\approx\; 1 - \tfrac{2}{n(n-1)}",
            font_size=36,
            color=GOOD_COLOR,
        ).to_edge(DOWN, buff=0.6)
        self.play(Write(caption), run_time=1.4)
        self.wait(2.0)

        self._clear_sub(extras=[g, caption])

    def _show_barbell(self):
        nodes = [1, 2, 3, 4, 5, 6]
        pos = {
            1: [-3.5,  1.2, 0],
            2: [-4.5, -0.6, 0],
            3: [-2.5, -0.6, 0],
            4: [ 2.5, -0.6, 0],
            5: [ 4.5, -0.6, 0],
            6: [ 3.5,  1.2, 0],
        }
        edges = [
            (1, 2), (2, 3), (1, 3),
            (4, 5), (5, 6), (4, 6),
            (3, 4),
        ]
        g = Graph(
            nodes, edges,
            labels=True,
            layout=pos,
            vertex_config={
                "radius": 0.34, "color": NODE_COLOR, "fill_opacity": 1.0,
            },
            edge_config={"stroke_color": EDGE_COLOR, "stroke_width": 5},
        )
        g.edges[(3, 4)].set_color(ACTIVE_COLOR).set_stroke(width=9)

        self.play(Create(g), run_time=1.6)

        ratio = VGroup(
            Text("Internal edges  :  6", font_size=24, color=TEXT_COLOR),
            Text("Bridge edges    :  1", font_size=24, color=ACTIVE_COLOR),
            Text("Prob(keep bridge on each step)  =  6 / 7", font_size=24, color=GOOD_COLOR),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        ratio.to_edge(DOWN, buff=0.5).shift(LEFT * 2.5)
        self.play(FadeIn(ratio), run_time=1.1)
        self.wait(2.2)

        self._clear_sub(extras=[g, ratio])

    def _show_cycle(self, n):
        pos = cycle_positions(n, radius=2.3, y_shift=-0.3)
        nodes = list(pos.keys())
        edges = [(i + 1, i + 2 if i + 2 <= n else 1) for i in range(n)]
        g = Graph(
            nodes, edges,
            labels=True,
            layout=pos,
            vertex_config={
                "radius": 0.30, "color": NODE_COLOR, "fill_opacity": 1.0,
            },
            edge_config={"stroke_color": EDGE_COLOR, "stroke_width": 5},
        )
        self.play(Create(g), run_time=1.4)

        # highlight the min-cut = any two edges
        e1, e2 = edges[0], edges[n // 2]
        self.play(
            g.edges[e1].animate.set_color(ALERT_COLOR).set_stroke(width=9),
            g.edges[e2].animate.set_color(ALERT_COLOR).set_stroke(width=9),
            run_time=0.9,
        )
        cap = Text(
            "True min-cut size = 2  (cut any two non-adjacent edges).",
            font_size=24,
            color=ALERT_COLOR,
        ).to_edge(DOWN, buff=0.55)
        self.play(FadeIn(cap), run_time=0.9)
        self.wait(1.8)

        prob = MathTex(
            r"\Pr[\text{failure in one step}] \;\approx\; \tfrac{2}{n}",
            font_size=34,
            color=ALERT_COLOR,
        ).to_edge(DOWN, buff=0.2)
        self.play(Write(prob), run_time=1.2)
        self.wait(1.7)

        self._clear_sub(extras=[g, cap, prob])

    def _show_medium(self):
        nodes = [1, 2, 3, 4, 5, 6, 7, 8]
        pos = {
            1: [-4.5,  1.8, 0],
            2: [-4.5, -1.8, 0],
            3: [-1.8,  2.5, 0],
            4: [-1.8, -2.5, 0],
            5: [ 1.8,  2.5, 0],
            6: [ 1.8, -2.5, 0],
            7: [ 4.5,  1.8, 0],
            8: [ 4.5, -1.8, 0],
        }
        edges = [
            (1, 2), (1, 3), (2, 4),
            (3, 4), (3, 5), (4, 6),
            (5, 6), (5, 7), (6, 8),
            (7, 8),
        ]
        g = Graph(
            nodes, edges,
            labels=True,
            layout=pos,
            vertex_config={
                "radius": 0.30, "color": NODE_COLOR, "fill_opacity": 1.0,
            },
            edge_config={"stroke_color": EDGE_COLOR, "stroke_width": 5},
        )
        self.play(Create(g), run_time=1.8)

        # one reasonable min-cut: {1,2} vs rest crosses (1,3),(2,4) -> 2 edges
        for key in [(1, 3), (2, 4)]:
            self.play(
                g.edges[key].animate.set_color(ACTIVE_COLOR).set_stroke(width=8),
                run_time=0.4,
            )

        cap = Text(
            "Success probability is neither tiny nor huge.",
            font_size=24,
            color=ACTIVE_COLOR,
        ).to_edge(DOWN, buff=0.6)
        self.play(FadeIn(cap), run_time=1.0)
        self.wait(2.0)

        self._clear_sub(extras=[g, cap])

    def _summary_panel(self):
        header = Text(
            "Karger's success rate  vs.  graph shape",
            font_size=32,
            color=ACTIVE_COLOR,
            weight="BOLD",
        )
        header.to_edge(UP, buff=1.3)

        rows = VGroup(
            Text("Best   (dumbbell)    :  very high success",
                 font_size=26, color=GOOD_COLOR),
            Text("Medium (random)      :  moderate success",
                 font_size=26, color=ACTIVE_COLOR),
            Text("Worst  (cycle)       :  ~ 1/n^2 success per run",
                 font_size=26, color=ALERT_COLOR),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        rows.next_to(header, DOWN, buff=0.6)

        self.play(FadeIn(header), run_time=0.8)
        for r in rows:
            self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.8)
            self.wait(0.3)

        closing = Text(
            "So... we repeat.   Enough retries  =>  near-certain success.",
            font_size=26,
            color=TEXT_COLOR,
        ).to_edge(DOWN, buff=0.8)
        self.play(FadeIn(closing), run_time=1.0)
        self.wait(3.0)

        self.play(FadeOut(header), FadeOut(rows), FadeOut(closing), run_time=0.7)
