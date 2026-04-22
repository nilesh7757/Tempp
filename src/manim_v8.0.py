from manim import *
import networkx as nx
import random
import numpy as np

config.background_color = "#0D1117"

# --- THEME COLORS ---
NODE_COLOR = "#58A6FF"
EDGE_COLOR = "#30363D"
ACTIVE_COLOR = "#F2CC60" # GOLD
ALERT_COLOR = "#FF7B72"  # CRIMSON
TEXT_COLOR = "#E6EDF3"

class MinCutV8(Scene):
    def construct(self):
        self.intro_credits()
        self.basics_with_arrows()
        self.problem_statement_chapter()
        self.kargers_logic_scenes()
        self.kargers_with_commentary()
        self.math_derivation_deep_dive()
        self.dry_run_best_case()
        self.dry_run_worst_case()
        self.dry_run_medium_case()
        self.algorithm_comparison_final()

    def slow_text_scene(self, lines, title=None, delay=5):
        self.clear()
        if title:
            t = Text(title, color=ACTIVE_COLOR, font_size=40).to_edge(UP, buff=1)
            self.play(Write(t))
        
        vgroup = VGroup(*[Text(line, font_size=28, color=TEXT_COLOR) for line in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.5)
        if title: vgroup.next_to(t, DOWN, buff=1)
        else: vgroup.move_to(ORIGIN)

        for line_mob in vgroup:
            self.play(FadeIn(line_mob, shift=RIGHT), run_time=2)
            self.wait(1)
        
        self.wait(delay)
        self.play(FadeOut(vgroup))
        if title: self.play(FadeOut(t))

    def intro_credits(self):
        title = Text("IT584: Approximation Algorithm", color=NODE_COLOR, font_size=44)
        subtitle = Text("The Randomized Min-Cut Masterclass (v8.0)", font_size=32)
        group = VGroup(title, subtitle).arrange(DOWN, buff=0.5)
        self.play(Write(group), run_time=3)
        self.wait(2)
        self.play(FadeOut(group))

        names = VGroup(
            Text("Nilesh Mori (202301473)", font_size=28),
            Text("Harsh Maheriya (202301470)", font_size=28),
            Text("Guidance: Prof. Rachit Chaya", font_size=28, color=ACTIVE_COLOR)
        ).arrange(DOWN, buff=0.4)
        self.play(FadeIn(names, shift=UP), run_time=2)
        self.wait(3)
        self.play(FadeOut(names))

    def basics_with_arrows(self):
        self.slow_text_scene([
            "Before we dive into the algorithm,",
            "let's define our environment.",
            "A Graph is built from two primitives."
        ], title="Chapter 1: The Foundations")

        self.clear()
        nodes = [1, 2, 3, 4, 5]
        edges = [(1,2), (2,3), (3,4), (4,5), (5,1), (2,4)]
        g = Graph(nodes, edges, layout="circular", labels=True,
                  vertex_config={"radius": 0.4, "color": NODE_COLOR},
                  edge_config={"stroke_color": EDGE_COLOR, "stroke_width": 6}).scale(2)
        
        self.play(Create(g), run_time=10)
        self.wait(2)

        arrow1 = Arrow(start=LEFT*4 + UP*2, end=g.vertices[1].get_center(), color=ACTIVE_COLOR)
        label1 = Text("Vertex (Node)", font_size=24).next_to(arrow1, LEFT)
        self.play(Create(arrow1), Write(label1))
        self.play(Indicate(g.vertices[1]))
        self.wait(3)

        arrow2 = Arrow(start=RIGHT*4 + UP*2, end=g.edges[(1,2)].get_center(), color=ACTIVE_COLOR)
        label2 = Text("Edge (Connection)", font_size=24).next_to(arrow2, RIGHT)
        self.play(Create(arrow2), Write(label2))
        self.play(g.edges[(1,2)].animate.set_color(ACTIVE_COLOR))
        self.wait(3)

        multi_text = Text("In Karger's, we allow 'Multigraphs':", font_size=24, color=ALERT_COLOR).to_edge(DOWN)
        self.play(Write(multi_text))
        self.wait(2)
        
        start_pt = g.vertices[2].get_center()
        end_pt = g.vertices[3].get_center()
        dist = np.linalg.norm(start_pt - end_pt)
        arc = ArcBetweenPoints(start_pt, end_pt, radius=dist, color=ACTIVE_COLOR)
        self.play(Create(arc))
        multi_label = Text("Multiple edges between same nodes.", font_size=20).next_to(arc, RIGHT)
        self.play(Write(multi_label))
        self.wait(5)
        self.play(FadeOut(VGroup(g, arrow1, arrow2, label1, label2, multi_text, arc, multi_label)))

    def problem_statement_chapter(self):
        self.slow_text_scene([
            "A 'Cut' partitions nodes into two non-empty sets: S and V-S.",
            "The size of the cut is the number of edges crossing the boundary.",
            "Objective: Find the partition that minimizes this size.",
            "This is the Global Minimum Cut (Min-Cut)."
        ], title="The Problem Statement")

    def kargers_logic_scenes(self):
        self.slow_text_scene([
            "Karger's algorithm is simple but powerful.",
            "It is based on a single operation: Edge Contraction.",
            "It doesn't use flows (like Ford-Fulkerson).",
            "It uses Randomness to find the solution."
        ], title="Karger's Algorithm Logic")
        
        self.slow_text_scene([
            "Step 1: Pick a random edge (u, v).",
            "Step 2: Merge nodes u and v into one Super-node.",
            "Step 3: Remove self-loops (edges inside the super-node).",
            "Step 4: Keep all other edges (parallel edges stay!).",
            "Repeat until only 2 super-nodes remain."
        ], title="The 4 Golden Rules of Contraction")

    def kargers_with_commentary(self):
        self.clear()
        nodes = [1, 2, 3, 4]
        edges = [(1,2), (2,3), (3,4), (4,1), (1,3)]
        g = Graph(nodes, edges, layout="circular", labels=True,
                  vertex_config={"radius": 0.4, "color": NODE_COLOR}).scale(2)
        
        log_box = RoundedRectangle(height=1.5, width=4, color=ACTIVE_COLOR, fill_opacity=0.1).to_corner(UR)
        log_title = Text("Action Log", font_size=18, color=ACTIVE_COLOR).next_to(log_box, UP, buff=0.1)
        self.add(log_box, log_title)

        self.play(Create(g), run_time=5)
        self.wait(2)

        msg1 = Text("Picking random edge (1,2)", font_size=16).move_to(log_box.get_center())
        self.play(Write(msg1))
        self.play(g.edges[(1,2)].animate.set_color(ACTIVE_COLOR))
        self.wait(2)
        
        msg1_2 = Text("Merging 2 into 1...", font_size=16).move_to(log_box.get_center())
        self.play(ReplacementTransform(msg1, msg1_2))
        self.play(g.vertices[2].animate.move_to(g.vertices[1]), run_time=4)
        self.wait(2)
        
        msg1_3 = Text("Redirecting neighbors of 2 to 1", font_size=16).move_to(log_box.get_center())
        self.play(ReplacementTransform(msg1_2, msg1_3))
        self.wait(4)

        self.play(FadeOut(VGroup(g, log_box, log_title, msg1_3)))

    def math_derivation_deep_dive(self):
        self.slow_text_scene([
            "Why does picking random edges work?",
            "If we pick a random edge, how likely is it",
            "to be one of the 'precious' min-cut edges?",
            "Let's see the math."
        ], title="Mathematical Intuition")

        self.clear()
        title = Text("Success Probability", color=ACTIVE_COLOR).to_edge(UP)
        
        step1 = MathTex("P(E_1) = 1 - \\frac{k}{m}", font_size=40).shift(UP*1.5)
        expl1 = Text("k = min-cut size, m = total edges", font_size=20).next_to(step1, DOWN)
        
        self.play(Write(title))
        self.play(Write(step1)); self.play(FadeIn(expl1))
        self.wait(4)
        
        step2 = MathTex("P(E_1) \\ge 1 - \\frac{2}{n} = \\frac{n-2}{n}", font_size=40).next_to(expl1, DOWN, buff=0.8)
        expl2 = Text("Because total edges m \u2265 nk/2", font_size=20).next_to(step2, DOWN)
        
        self.play(Write(step2)); self.play(FadeIn(expl2))
        self.wait(5)
        
        self.play(FadeOut(step1, expl1, step2, expl2))
        
        final = MathTex("P(\\text{Success}) \\ge \\frac{2}{n(n-1)}", color=YELLOW, font_size=60)
        self.play(Write(final), run_time=4)
        self.wait(6)
        self.play(FadeOut(final), FadeOut(title))

    def dry_run_best_case(self):
        self.slow_text_scene([
            "Best Case: The Dumbbell Graph.",
            "The graph consists of two dense clusters.",
            "Internal edges are many, bridge edges are few.",
            "Random selection protects the bridge."
        ], title="Dry Run: Optimal Case")

        self.clear()
        pos = {
            1: [-4, 2, 0], 2: [-5, 0, 0], 3: [-4, -2, 0], 4: [-2.5, -1, 0], 5: [-2.5, 1, 0],
            6: [4, 2, 0], 7: [5, 0, 0], 8: [4, -2, 0], 9: [2.5, -1, 0], 10: [2.5, 1, 0]
        }
        nodes = list(range(1, 11))
        edges = [(1,2),(2,3),(3,4),(4,5),(5,1),(1,3),(2,4),(3,5),
                 (6,7),(7,8),(8,9),(9,10),(10,6),(6,8),(7,9),(8,10),
                 (5,10)]
        
        g = Graph(nodes, edges, layout=pos, labels=True,
                  vertex_config={"radius": 0.35, "color": NODE_COLOR}).scale(1.1)
        
        self.play(Create(g), run_time=12)
        self.wait(3)
        
        bridge_label = Text("THE MIN-CUT BRIDGE", color=GOLD, font_size=20).next_to(g.edges[(5,10)], UP)
        self.play(Write(bridge_label))
        self.play(g.edges[(5,10)].animate.set_color(GOLD).set_stroke(width=10))
        self.wait(4)
        
        reason = Text("Internal edges are far more likely to be picked.", 
                      font_size=24, color=TEXT_COLOR).to_edge(DOWN, buff=1)
        self.play(FadeIn(reason))
        self.wait(8)
        self.play(FadeOut(VGroup(g, bridge_label, reason)))

    def dry_run_worst_case(self):
        self.slow_text_scene([
            "Worst Case: The Cycle Graph.",
            "Every edge has an equal chance of being part of a min-cut.",
            "There are no 'safe' zones.",
            "The probability bound is tight here."
        ], title="Dry Run: Worst Case")

        self.clear()
        n = 10
        g = Graph(list(range(n)), list(nx.cycle_graph(n).edges()), 
                  layout="circular", labels=True,
                  vertex_config={"radius": 0.4, "color": NODE_COLOR}).scale(2.5)
        
        self.play(Create(g), run_time=10)
        self.wait(3)
        
        comment = Text("Every edge pick is equally dangerous.", font_size=24).to_edge(DOWN)
        self.play(Write(comment))
        self.wait(6)
        self.play(FadeOut(VGroup(g, comment)))

    def dry_run_medium_case(self):
        self.slow_text_scene([
            "Medium Case: Random Graph G(n, p).",
            "This shows average, unstructured connectivity.",
            "Success probability falls between Best and Worst cases.",
            "Demonstrates the real-world behavior."
        ], title="Dry Run: Medium Case")

        self.clear()
        G_mid = nx.gnp_random_graph(12, 0.4, seed=42)
        g = Graph(list(G_mid.nodes()), list(G_mid.edges()), layout="spring", labels=True,
                  vertex_config={"radius": 0.4, "color": NODE_COLOR}).scale(2)
        
        self.play(Create(g), run_time=10)
        self.wait(5)
        
        msg = Text("Typical performance on unstructured data.", font_size=24).to_edge(DOWN)
        self.play(Write(msg))
        self.wait(8)
        self.play(FadeOut(VGroup(g, msg)))

    def algorithm_comparison_final(self):
        self.clear()
        title = Text("The Min-Cut Hierarchy", color=ACTIVE_COLOR).to_edge(UP)
        table = Table(
            [["Karger", "Randomized", "O(V\u00b2 E)", "2 / V\u00b2"],
             ["Karger-Stein", "Recursive", "O(V\u00b2 log\u00b3 V)", "1 / log V"],
             ["Stoer-Wagner", "Deterministic", "O(VE + V\u00b2 log V)", "100%"],
             ["Max-Flow", "Flow-Based", "O(V\u00b2 E\u00b2)", "100%"]],
            col_labels=[Text("Name"), Text("Type"), Text("Complexity"), Text("Success")],
            include_outer_lines=True
        ).scale(0.6).shift(DOWN*0.5)
        
        self.play(Write(title))
        self.play(Create(table), run_time=6)
        self.wait(10)
        
        thanks = Text("Thank you for watching!", font_size=36, color=ACTIVE_COLOR).to_edge(DOWN)
        self.play(FadeIn(thanks))
        self.wait(10)
