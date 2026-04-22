from manim import *
import networkx as nx
import random

config.background_color = "#0D1117"

# --- THEME COLORS ---
NODE_COLOR = "#58A6FF"
EDGE_COLOR = "#30363D"
ACTIVE_COLOR = "#F2CC60" # GOLD
ALERT_COLOR = "#FF7B72"  # CRIMSON
TEXT_COLOR = "#E6EDF3"

class MinCutV7(Scene):
    def construct(self):
        self.intro_credits()
        self.basics_chapter()
        self.problem_statement_chapter()
        self.kargers_algorithm_chapter()
        self.cases_chapter()
        self.karger_stein_chapter()
        self.deterministic_chapter()
        self.conclusion_chapter()

    def slow_text_scene(self, lines, title=None, delay=5):
        """Helper to show text-only explanation scenes with clean layout."""
        self.clear()
        if title:
            t = Text(title, color=ACTIVE_COLOR, font_size=40).to_edge(UP, buff=1)
            self.play(Write(t))
            self.wait(1)
        
        vgroup = VGroup(*[Text(line, font_size=28, color=TEXT_COLOR) for line in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.5)
        if title:
            vgroup.next_to(t, DOWN, buff=1)
        else:
            vgroup.move_to(ORIGIN)

        for line_mob in vgroup:
            self.play(FadeIn(line_mob, shift=RIGHT), run_time=2)
            self.wait(2)
        
        self.wait(delay)
        self.play(FadeOut(vgroup))
        if title: self.play(FadeOut(t))

    def intro_credits(self):
        title = Text("IT584: Approximation Algorithm", color=NODE_COLOR, font_size=44)
        subtitle = Text("The Randomized Min-Cut Compendium (v7.0)", font_size=32)
        group = VGroup(title, subtitle).arrange(DOWN, buff=0.5)
        self.play(Write(group), run_time=3)
        self.wait(2)
        self.play(FadeOut(group))

        names = VGroup(
            Text("Student 1: Nilesh Mori (202301473)", font_size=28),
            Text("Student 2: Harsh Maheriya (202301470)", font_size=28),
            Text("Guidance: Prof. Rachit Chaya", font_size=28, color=ACTIVE_COLOR)
        ).arrange(DOWN, buff=0.4)
        self.play(FadeIn(names, shift=UP), run_time=2)
        self.wait(4)
        self.play(FadeOut(names))

    def basics_chapter(self):
        self.slow_text_scene([
            "1. A graph G consists of Nodes (V) and Edges (E).",
            "2. Nodes are individual points (1, 2, 3...).",
            "3. Edges are the connections between them.",
            "4. Connectivity: A path must exist between any two nodes.",
            "5. Multigraph: Can have multiple edges between same nodes."
        ], title="The Foundations: Graph Basics")

    def problem_statement_chapter(self):
        self.slow_text_scene([
            "What is a 'Cut'?",
            "A cut partitions nodes into two non-empty sets: S and V-S.",
            "Size of the cut = Number of edges crossing the partition.",
            "Objective: Find the Global Minimum Cut (Min-Cut)."
        ], title="The Problem Statement")

        # FORMULA SCENE
        self.clear()
        f_title = Text("The Objective Function", color=ACTIVE_COLOR).to_edge(UP)
        formula = MathTex(
            "min | \{ (u, v) \in E : u \in S, v \in V \setminus S \} |",
            font_size=48
        ).move_to(ORIGIN)
        expl = Text("Find sets S and V-S that minimize the edges between them.", font_size=24).next_to(formula, DOWN, buff=1)
        self.play(Write(f_title))
        self.play(Write(formula), run_time=3)
        self.play(FadeIn(expl))
        self.wait(6)
        self.play(FadeOut(f_title), FadeOut(formula), FadeOut(expl))

    def kargers_algorithm_chapter(self):
        self.slow_text_scene([
            "Karger's algorithm uses RANDOMIZED edge contraction.",
            "Logic Step 1: Pick an edge (u, v) uniformly at random.",
            "Logic Step 2: Merge nodes u and v into one 'Super-node'.",
            "Logic Step 3: Remove self-loops (edges within the super-node).",
            "Logic Step 4: KEEP parallel edges to maintain cut counts.",
            "Repeat until only 2 super-nodes remain."
        ], title="Algorithm 1: Karger's Randomized Contraction")

        # DERIVATION SCENE
        self.clear()
        d_title = Text("Success Probability Derivation", color=ACTIVE_COLOR).to_edge(UP)
        step1 = MathTex("P(E_1) = 1 - \\frac{k}{m} \\ge 1 - \\frac{2}{n}", font_size=40).shift(UP*1)
        step2 = MathTex("P(\text{Success}) = \\prod_{i=1}^{n-2} \\frac{n-i-1}{n-i+1}", font_size=40).next_to(step1, DOWN)
        step3 = MathTex("= \\frac{2}{n(n-1)}", color=YELLOW, font_size=60).next_to(step2, DOWN, buff=0.8)
        
        self.play(Write(d_title))
        self.play(Write(step1), run_time=3); self.wait(2)
        self.play(Write(step2), run_time=3); self.wait(2)
        self.play(Write(step3), run_time=4); self.wait(5)
        self.play(FadeOut(d_title), FadeOut(step1), FadeOut(step2), FadeOut(step3))

    def cases_chapter(self):
        # CASE 1: BEST (Dumbbell)
        self.slow_text_scene([
            "Case 1: The Optimal Case (Dumbbell Graph).",
            "Structure: Two dense clusters (cliques) connected by a bridge.",
            "Reason: Randomly picking an edge is 99% likely to hit a cluster.",
            "The bridge edge is almost always safe from contraction."
        ], title="Dry Run: Optimal Case")

        self.clear()
        nodes = list(range(1, 11))
        # Bridge is between 1 and 6
        edges = [(1,2), (2,3), (3,4), (4,5), (5,1), (1,3), (2,4), # Cluster A
                 (6,7), (7,8), (8,9), (9,10), (10,6), (6,8), (7,9), # Cluster B
                 (1,6)] # Bridge
        g = Graph(nodes, edges, layout="spring", labels=True,
                  vertex_config={"radius": 0.3, "color": NODE_COLOR},
                  edge_config={"stroke_color": EDGE_COLOR}).scale(1.5)
        self.play(Create(g), run_time=8) # Very slow draw
        self.wait(3)
        self.play(g.edges[(1,6)].animate.set_color(ACTIVE_COLOR).set_stroke(width=8))
        self.wait(4)
        self.play(FadeOut(g))

        # CASE 2: WORST (Cycle)
        self.slow_text_scene([
            "Case 2: The Worst Case (Cycle Graph).",
            "Structure: Nodes connected in a simple ring.",
            "Reason: Every edge is equally important.",
            "Success probability is at its theoretical minimum."
        ], title="Dry Run: Worst Case")

        self.clear()
        c_nodes = list(range(1, 9))
        c_edges = [(1,2), (2,3), (3,4), (4,5), (5,6), (6,7), (7,8), (8,1)]
        g_cycle = Graph(c_nodes, c_edges, layout="circular", labels=True,
                        vertex_config={"radius": 0.3, "color": NODE_COLOR},
                        edge_config={"stroke_color": EDGE_COLOR}).scale(1.5)
        self.play(Create(g_cycle), run_time=8)
        self.wait(4)
        # Show one contraction
        self.play(g_cycle.edges[(1,2)].animate.set_color(ACTIVE_COLOR))
        self.play(g_cycle.vertices[2].animate.move_to(g_cycle.vertices[1]), run_time=4)
        self.wait(3)
        self.play(FadeOut(g_cycle))

    def karger_stein_chapter(self):
        self.slow_text_scene([
            "Karger's algorithm is slow because it repeats the whole process.",
            "Karger-Stein improves this with a RECURSIVE strategy.",
            "Insight: Early contractions are safe, late ones are deadly.",
            "Solution: Contract to n/\u221A2 nodes, then branch into 2 tasks.",
            "This boosts success to \u03a9(1/log n)."
        ], title="Algorithm 2: Karger-Stein (Recursive)")

    def deterministic_chapter(self):
        self.slow_text_scene([
            "Algorithm 3: Stoer-Wagner",
            "Deterministic: No randomness involved.",
            "Works by merging the most tightly connected vertices.",
            "Guarantees a 100% correct min-cut every time."
        ], title="Deterministic Alternatives")

    def conclusion_chapter(self):
        self.clear()
        title = Text("Final Algorithm Comparison", color=ACTIVE_COLOR).to_edge(UP)
        table = Table(
            [["Karger", "O(V\u00b2 E)", "Low"],
             ["Karger-Stein", "O(V\u00b2 log\u00b3 V)", "Med-High"],
             ["Stoer-Wagner", "O(VE + V\u00b2 log V)", "100%"]],
            col_labels=[Text("Name"), Text("Complexity"), Text("Accuracy")],
            include_outer_lines=True
        ).scale(0.7).shift(DOWN*0.5)
        
        self.play(Write(title))
        self.play(Create(table), run_time=5)
        self.wait(10)
        
        final = Text("Randomization: Bridging Simplicity and Speed.", font_size=32, color=NODE_COLOR).to_edge(DOWN)
        self.play(Write(final))
        self.wait(10)
