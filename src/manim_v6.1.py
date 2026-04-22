from manim import *
import networkx as nx
import random

config.background_color = "#0D1117"

NODE_COLOR = "#58A6FF"
EDGE_COLOR = "#30363D"
ACTIVE_COLOR = "#F2CC60"
ALERT_COLOR = "#FF7B72"

class UltimateMinCutCompendium(Scene):
    def construct(self):
        self.chapter_1()
        self.chapter_2()
        self.chapter_3()
        self.chapter_4()
        self.chapter_5()
        self.chapter_6()

    def slow_wait(self, t=3):
        self.wait(t)

    def chapter_1(self):
        # 1.1 Intro
        title = Text("Approximation Algorithm: Min-Cut", font_size=40, color=NODE_COLOR)
        subtitle = Text("Presented by: Nilesh Mori & Harsh Maheriya", font_size=24)
        prof = Text("Under the Guidance of: Prof. Rachit Chaya", font_size=24, color=ACTIVE_COLOR)
        
        group = VGroup(title, subtitle, prof).arrange(DOWN, buff=0.5)
        self.play(FadeIn(group, shift=UP), run_time=2)
        self.slow_wait(4)
        self.play(FadeOut(group))

        # 1.2 Graph Basics
        title_basics = Text("1. The Foundations", font_size=36, color=ACTIVE_COLOR).to_edge(UP)
        self.play(Write(title_basics))

        g_text = Text("A Graph G = (V, E)", font_size=32).move_to(UP*2)
        self.play(FadeIn(g_text))
        
        nodes = [0,1,2,3,4]
        edges = [(0,1), (1,2), (2,3), (3,4), (4,0), (0,2)]
        g = Graph(nodes, edges, 
                  layout="circular", 
                  vertex_config={"radius": 0.3, "color": NODE_COLOR, "fill_opacity": 1},
                  edge_config={"stroke_color": EDGE_COLOR, "stroke_width": 4}).scale(1.5).shift(DOWN*0.5)
        
        self.play(Create(g), run_time=3)
        self.slow_wait(2)
        
        # 1.3 The Global Challenge
        def_text = Text("Global Min-Cut: Partition vertices to minimize crossing edges.", font_size=24).to_edge(DOWN)
        self.play(Write(def_text))
        self.slow_wait(3)

        # Highlight a cut
        cut_line = DashedLine(UP*2 + LEFT, DOWN*2 + RIGHT, color=ALERT_COLOR)
        self.play(Create(cut_line), run_time=2)
        self.play(g.edges[(0,1)].animate.set_color(ALERT_COLOR),
                  g.edges[(0,2)].animate.set_color(ALERT_COLOR),
                  g.edges[(3,4)].animate.set_color(ALERT_COLOR))
        self.slow_wait(3)
        
        self.play(FadeOut(g), FadeOut(cut_line), FadeOut(g_text), FadeOut(def_text), FadeOut(title_basics))

    def chapter_2(self):
        title = Text("2. Karger's Randomized Contraction", font_size=36, color=ACTIVE_COLOR).to_edge(UP)
        self.play(Write(title))

        # 2.1 Mechanism
        mech_text = Text("Fundamental Operation: Edge Contraction", font_size=30).shift(UP*2)
        self.play(FadeIn(mech_text))
        self.slow_wait(2)

        nodes = [1, 2, 3, 4]
        edges = [(1, 2), (2, 3), (3, 4), (4, 1), (1, 3)]
        g = Graph(nodes, edges, layout="circular",
                  vertex_config={"radius": 0.3, "color": NODE_COLOR, "fill_opacity": 1},
                  edge_config={"stroke_color": EDGE_COLOR, "stroke_width": 4}).scale(1.5).shift(DOWN*0.5)
        self.play(Create(g))
        self.slow_wait(2)

        rule1 = Text("Rule 1: Pick an edge uniformly at random.", font_size=24).to_edge(DOWN)
        self.play(Write(rule1))
        self.play(g.edges[(1,2)].animate.set_color(ACTIVE_COLOR).set_stroke(width=8))
        self.slow_wait(3)

        rule2 = Text("Rule 2: Merge the endpoints into a super-node.", font_size=24).to_edge(DOWN)
        self.play(ReplacementTransform(rule1, rule2))
        
        n1, n2 = g.vertices[1], g.vertices[2]
        self.play(n1.animate.move_to(ORIGIN), n2.animate.move_to(ORIGIN), run_time=3)
        self.slow_wait(2)

        rule3 = Text("Rule 3: Keep parallel edges, remove self-loops.", font_size=24).to_edge(DOWN)
        self.play(ReplacementTransform(rule2, rule3))
        self.slow_wait(3)

        self.play(FadeOut(g), FadeOut(mech_text), FadeOut(rule3), FadeOut(title))

    def chapter_3(self):
        title = Text("3. Karger-Stein (Recursive Evolution)", font_size=36, color=ACTIVE_COLOR).to_edge(UP)
        self.play(Write(title))

        risk_text = Text("Insight: Late contractions are highly risky.", font_size=30).shift(UP*2)
        self.play(FadeIn(risk_text))
        self.slow_wait(3)

        tree_text = Text("Solution: Branch the process at n/\u221A2 nodes.", font_size=24).to_edge(DOWN)
        self.play(Write(tree_text))

        # Simple tree visual
        root = Dot(UP*1, color=NODE_COLOR, radius=0.2)
        l1 = Dot(LEFT*2 + DOWN*1, color=NODE_COLOR, radius=0.2)
        r1 = Dot(RIGHT*2 + DOWN*1, color=NODE_COLOR, radius=0.2)
        
        e1 = Line(root, l1, color=EDGE_COLOR)
        e2 = Line(root, r1, color=EDGE_COLOR)

        self.play(FadeIn(root))
        self.play(Create(e1), Create(e2))
        self.play(FadeIn(l1), FadeIn(r1))
        self.slow_wait(3)

        result_text = Text("Boosts success from 1/n\u00b2 to \u03a9(1/log n).", font_size=28, color=ACTIVE_COLOR).next_to(root, UP)
        self.play(Write(result_text))
        self.slow_wait(3)

        self.play(FadeOut(VGroup(title, risk_text, tree_text, root, l1, r1, e1, e2, result_text)))

    def chapter_4(self):
        title = Text("4. Stoer-Wagner (Deterministic)", font_size=36, color=ACTIVE_COLOR).to_edge(UP)
        self.play(Write(title))

        desc = Text("Finds global min-cut deterministically without flows.", font_size=30).shift(UP*2)
        self.play(FadeIn(desc))
        self.slow_wait(3)

        phase_text = Text("Minimum Cut Phase: Greedily merge most tightly connected vertices.", font_size=24).to_edge(DOWN)
        self.play(Write(phase_text))

        # Visual of a graph with edge weights
        nodes = [0,1,2]
        edges = [(0,1), (1,2), (0,2)]
        layout_dict = {0: UP, 1: LEFT + DOWN, 2: RIGHT + DOWN}
        g = Graph(nodes, edges, layout=layout_dict,
                  vertex_config={"radius": 0.3, "color": NODE_COLOR, "fill_opacity": 1},
                  edge_config={"stroke_color": EDGE_COLOR, "stroke_width": 4}).scale(1.5).shift(DOWN*0.5)
        
        self.play(Create(g))
        w1 = Text("10", font_size=20).next_to(g.edges[(0,1)], UP)
        w2 = Text("2", font_size=20).next_to(g.edges[(1,2)], RIGHT)
        w3 = Text("3", font_size=20).next_to(g.edges[(0,2)], LEFT)
        self.play(FadeIn(w1), FadeIn(w2), FadeIn(w3))
        self.slow_wait(2)

        self.play(g.edges[(0,1)].animate.set_color(ACTIVE_COLOR))
        self.slow_wait(2)

        self.play(FadeOut(VGroup(title, desc, phase_text, g, w1, w2, w3)))

    def chapter_5(self):
        title = Text("5. Ford-Fulkerson (Max-Flow)", font_size=36, color=ACTIVE_COLOR).to_edge(UP)
        self.play(Write(title))

        duality = Text("Max-Flow = Min-Cut", font_size=36, color=NODE_COLOR).shift(UP*1.5)
        self.play(FadeIn(duality))
        self.slow_wait(2)

        constraint = Text("Requires a fixed Source (S) and Sink (T).", font_size=28).next_to(duality, DOWN, buff=1)
        self.play(Write(constraint))
        self.slow_wait(3)

        bottleneck = Text("To find GLOBAL min-cut, must run n-1 times!\nToo slow for simple unweighted graphs.", font_size=24, color=ALERT_COLOR).next_to(constraint, DOWN, buff=1)
        self.play(Write(bottleneck))
        self.slow_wait(4)

        self.play(FadeOut(VGroup(title, duality, constraint, bottleneck)))

    def chapter_6(self):
        title = Text("6. The Min-Cut Compendium", font_size=36, color=ACTIVE_COLOR).to_edge(UP)
        self.play(Write(title))

        table = Table(
            [["Karger", "Random", "O(V^2 E)", "Low (~2/V^2)"],
             ["Karger-Stein", "Random", "O(V^2 log^3 V)", "High (~1/log V)"],
             ["Stoer-Wagner", "Deter.", "O(VE + V^2 log V)", "100%"],
             ["Ford-Fulkerson", "Flow", "O(V E^2)", "100%"]],
            col_labels=[Text("Algorithm"), Text("Type"), Text("Complexity"), Text("Success Rate")],
            include_outer_lines=True,
            line_config={"stroke_color": EDGE_COLOR},
            element_to_mobject_config={"font_size": 20, "color": WHITE}
        ).scale(0.7).shift(DOWN*0.5)

        self.play(Create(table), run_time=4)
        self.slow_wait(5)

        final = Text("Approximation bridges complexity and efficiency.", font_size=28, color=ACTIVE_COLOR).to_edge(DOWN)
        self.play(FadeIn(final))
        self.slow_wait(5)
