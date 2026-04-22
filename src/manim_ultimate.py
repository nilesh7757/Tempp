from manim import *
import networkx as nx
import random
import numpy as np

config.background_color = "#0D1117"

# --- DESIGN SYSTEM ---
NODE_COLOR = "#58A6FF"
EDGE_COLOR = "#30363D"
ACTIVE_COLOR = "#F2CC60" # GOLD
ALERT_COLOR = "#FF7B72"  # CRIMSON
TEXT_COLOR = "#E6EDF3"
MATH_COLOR = "#7EE787"   # GREEN

class MinCutMasterclass(Scene):
    def construct(self):
        # 1. Opening
        self.intro_credits()
        
        # 2. Foundations (Arrows & Primitives)
        self.foundations_with_arrows()
        
        # 3. Karger's + Live Math Overlay
        self.kargers_theory()
        self.kargers_live_math_run()
        
        # 4. THE ARENA: Algorithmic Stress Test
        # (Using a shared 10-node Medium graph)
        shared_graph_data = self.get_arena_graph()
        self.arena_intro()
        self.arena_round_karger(shared_graph_data)
        self.arena_round_stein(shared_graph_data)
        self.arena_round_stoer_wagner(shared_graph_data)
        self.arena_round_max_flow(shared_graph_data)
        
        # 5. Theoretical Comparison (Best/Worst)
        self.best_vs_worst_deep_dive()
        
        # 6. Conclusion
        self.final_grand_table()

    # --- HELPERS ---
    def slow_text_scene(self, lines, title=None, delay=4):
        self.clear()
        if title:
            t = Text(title, color=ACTIVE_COLOR, font_size=42).to_edge(UP, buff=0.8)
            self.play(Write(t))
        
        vgroup = VGroup()
        for line in lines:
            icon = MathTex("\\rightarrow", color=ACTIVE_COLOR, font_size=30)
            txt = Text(line, font_size=26, color=TEXT_COLOR)
            item = VGroup(icon, txt).arrange(RIGHT, buff=0.3)
            vgroup.add(item)
            
        vgroup.arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        if title: vgroup.next_to(t, DOWN, buff=0.8)
        else: vgroup.move_to(ORIGIN)

        for item in vgroup:
            self.play(FadeIn(item, shift=RIGHT), run_time=2)
            self.wait(1.5)
        self.wait(delay)
        self.play(FadeOut(vgroup))
        if title: self.play(FadeOut(t))

    def get_arena_graph(self):
        # Deterministic medium graph for all rounds
        nodes = list(range(1, 11))
        edges = [(1,2),(2,3),(3,1),(4,5),(5,6),(6,4),(7,8),(8,9),(9,7),
                 (1,4),(4,7),(3,10),(6,10),(9,10)]
        pos = {
            1: [-4, 2, 0], 2: [-5, 0, 0], 3: [-4, -2, 0],
            4: [0, 3, 0], 5: [1.5, 1.5, 0], 6: [0, 0, 0],
            7: [4, 2, 0], 8: [5, 0, 0], 9: [4, -2, 0],
            10: [0, -3, 0]
        }
        return {"nodes": nodes, "edges": edges, "pos": pos}

    # --- SCENES ---
    def intro_credits(self):
        title = Text("IT584: Approximation Algorithm", color=NODE_COLOR, font_size=48)
        subtitle = Text("Min-Cut Masterclass (Version 10.0)", font_size=34)
        credits = VGroup(
            Text("By: Nilesh Mori & Harsh Maheriya", font_size=26),
            Text("Guide: Prof. Rachit Chaya", font_size=26, color=ACTIVE_COLOR)
        ).arrange(DOWN, buff=0.3)
        group = VGroup(title, subtitle, credits).arrange(DOWN, buff=0.6)
        self.play(FadeIn(group, shift=UP), run_time=4)
        self.wait(4)
        self.play(FadeOut(group))

    def foundations_with_arrows(self):
        self.slow_text_scene([
            "Before we merge, we must define.",
            "A Graph is more than just dots and lines.",
            "It is a complex web of connectivity."
        ], title="Chapter 1: The Primitives")

        self.clear()
        nodes = [1, 2, 3, 4, 5]
        edges = [(1,2), (2,3), (3,4), (4,5), (5,1)]
        g = Graph(nodes, edges, layout="circular", labels=True,
                  vertex_config={"radius": 0.4, "color": NODE_COLOR}).scale(2)
        self.play(Create(g), run_time=8)

        # Arrow Annotations
        arr1 = Arrow(start=LEFT*5 + UP*2, end=g.vertices[1].get_center(), color=ACTIVE_COLOR)
        lbl1 = Text("Vertex: An atomic unit", font_size=24).next_to(arr1, LEFT)
        self.play(Create(arr1), Write(lbl1))
        self.wait(3)

        arr2 = Arrow(start=RIGHT*5 + DOWN*2, end=g.edges[(2,3)].get_center(), color=ACTIVE_COLOR)
        lbl2 = Text("Edge: A relation", font_size=24).next_to(arr2, RIGHT)
        self.play(Create(arr2), Write(lbl2))
        self.wait(4)

        self.play(FadeOut(g, arr1, lbl1, arr2, lbl2))

    def kargers_theory(self):
        self.slow_text_scene([
            "Algorithm 1: Karger's Contraction.",
            "Observation: Min-cut edges are few in number.",
            "Randomly contracting edges is UNLIKELY to hit a min-cut edge.",
            "If we survive n-2 contractions, we win."
        ], title="The Probabilistic Intuition")

    def kargers_live_math_run(self):
        self.clear()
        # 8-node cycle
        n = 8
        g = Graph(list(range(n)), list(nx.cycle_graph(n).edges()), 
                  layout="circular", labels=True,
                  vertex_config={"radius": 0.3, "color": NODE_COLOR}).scale(1.8).to_edge(LEFT, buff=1)
        
        # MATH SIDEBAR
        sidebar_bg = RoundedRectangle(height=6, width=5, color=EDGE_COLOR, fill_opacity=0.1).to_edge(RIGHT, buff=1)
        sidebar_title = Text("Survival Probability Tracker", font_size=24, color=ACTIVE_COLOR).next_to(sidebar_bg, UP)
        self.add(sidebar_bg, sidebar_title)
        
        prob_formula = MathTex("P(Success) = \\prod_{i=0}^{n-3} \\left( 1 - \\frac{2}{n-i} \\right)", font_size=32).move_to(sidebar_bg.get_center() + UP*2)
        self.play(Create(g), Write(prob_formula), run_time=5)
        
        current_p_label = Text("Current Prob:", font_size=20).next_to(prob_formula, DOWN, buff=1)
        current_p_val = DecimalNumber(1.0, num_decimal_places=4, color=MATH_COLOR).next_to(current_p_label, RIGHT)
        self.play(Write(current_p_label), FadeIn(current_p_val))
        
        p = 1.0
        for i in range(3):
            # Contraction logic
            u, v = i, i+1
            step_math = MathTex(f"\\times \\frac{{ {n-i-2} }}{{ {n-i} }}", font_size=28).next_to(current_p_val, DOWN)
            
            self.play(g.edges[(u,v)].animate.set_color(ACTIVE_COLOR))
            self.play(g.vertices[v].animate.move_to(g.vertices[u]), Write(step_math), run_time=3)
            
            p *= (n-i-2)/(n-i)
            self.play(current_p_val.animate.set_value(p), FadeOut(step_math))
            self.wait(2)

        self.play(FadeOut(g, sidebar_bg, sidebar_title, prob_formula, current_p_label, current_p_val))

    def arena_intro(self):
        self.slow_text_scene([
            "Welcome to THE ARENA.",
            "We will run 4 different algorithms on the SAME graph.",
            "Watch how each 'thinks' differently to find the Min-Cut."
        ], title="The Algorithmic Stress Test")

    def arena_round_karger(self, data):
        title = Text("Arena Round 1: Karger's (Random)", color=ACTIVE_COLOR).to_edge(UP)
        g = Graph(data["nodes"], data["edges"], layout=data["pos"], labels=True,
                  vertex_config={"radius": 0.25, "color": NODE_COLOR}).scale(1.2)
        self.play(Write(title), Create(g), run_time=5)
        
        commentary = Text("Thinking: 'I'll just pick edges blindly.'", font_size=20, color=ALERT_COLOR).to_edge(DOWN)
        self.play(Write(commentary))
        self.wait(4)
        
        # Simple random pick
        self.play(g.edges[(1,2)].animate.set_color(ACTIVE_COLOR))
        self.play(g.vertices[2].animate.move_to(g.vertices[1]), run_time=3)
        self.wait(4)
        self.play(FadeOut(g, title, commentary))

    def arena_round_stein(self, data):
        title = Text("Arena Round 2: Karger-Stein (Branching)", color=ACTIVE_COLOR).to_edge(UP)
        g = Graph(data["nodes"], data["edges"], layout=data["pos"], labels=True,
                  vertex_config={"radius": 0.25, "color": NODE_COLOR}).scale(1.2)
        self.play(Write(title), Create(g), run_time=5)
        
        commentary = Text("Thinking: 'Early steps are safe. I'll branch at n=8.'", font_size=20, color=MATH_COLOR).to_edge(DOWN)
        self.play(Write(commentary))
        self.wait(4)
        
        # Visualize a split
        g1 = g.copy().scale(0.4).to_edge(LEFT, buff=1)
        g2 = g.copy().scale(0.4).to_edge(RIGHT, buff=1)
        self.play(FadeOut(g), FadeIn(g1), FadeIn(g2))
        t1 = Text("Trial 1", font_size=20).next_to(g1, UP)
        t2 = Text("Trial 2", font_size=20).next_to(g2, UP)
        self.play(Write(t1), Write(t2))
        self.wait(5)
        self.play(FadeOut(VGroup(g1, g2, t1, t2, title, commentary)))

    def arena_round_stoer_wagner(self, data):
        title = Text("Arena Round 3: Stoer-Wagner (Deterministic)", color=ACTIVE_COLOR).to_edge(UP)
        g = Graph(data["nodes"], data["edges"], layout=data["pos"], labels=True,
                  vertex_config={"radius": 0.25, "color": NODE_COLOR}).scale(1.2).to_edge(LEFT, buff=1)
        
        # ADJACENCY TABLE
        table = Table(
            [["2", "1"], ["3", "1"], ["4", "1"], ["10", "1"]],
            col_labels=[Text("Node"), Text("Weight to A")],
            include_outer_lines=True
        ).scale(0.4).to_edge(RIGHT, buff=1)
        
        self.play(Write(title), Create(g), Create(table), run_time=5)
        commentary = Text("Thinking: 'Who is most tightly connected to my set?'", font_size=20, color=ACTIVE_COLOR).to_edge(DOWN)
        self.play(Write(commentary))
        self.wait(6)
        self.play(FadeOut(g, title, table, commentary))

    def arena_round_max_flow(self, data):
        title = Text("Arena Round 4: Max-Flow (Pipelines)", color=ACTIVE_COLOR).to_edge(UP)
        g = Graph(data["nodes"], data["edges"], layout=data["pos"], labels=True,
                  vertex_config={"radius": 0.25, "color": NODE_COLOR}).scale(1.2)
        self.play(Write(title), Create(g), run_time=5)
        
        # S and T highlight
        self.play(g.vertices[1].animate.set_color(ACTIVE_COLOR), g.vertices[7].animate.set_color(ALERT_COLOR))
        lbl_s = Text("Source (S)", font_size=18).next_to(g.vertices[1], LEFT)
        lbl_t = Text("Sink (T)", font_size=18).next_to(g.vertices[7], RIGHT)
        self.play(Write(lbl_s), Write(lbl_t))
        
        # Animate water flow
        paths = [(1,4), (4,7)]
        for u, v in paths:
            self.play(g.edges[(u,v)].animate.set_color(BLUE).set_stroke(width=10), run_time=2)
        
        self.wait(5)
        self.play(FadeOut(g, title, lbl_s, lbl_t))

    def best_vs_worst_deep_dive(self):
        self.slow_text_scene([
            "Conclusion of Cases:",
            "Karger loves Density (Dumbbell).",
            "Stoer-Wagner loves Structure (Cycle).",
            "There is no 'One Size Fits All' in Approximation."
        ], title="Chapter 5: Comparative Analysis")

    def final_grand_table(self):
        self.clear()
        title = Text("The Definitve Min-Cut Comparison", color=ACTIVE_COLOR).to_edge(UP)
        table = Table(
            [["Karger", "Probabilistic", "O(V\u00b2 E)", "Low"],
             ["Karger-Stein", "Recursive", "O(V\u00b2 log\u00b3 V)", "Med-High"],
             ["Stoer-Wagner", "Deterministic", "O(VE + V\u00b2 log V)", "100%"],
             ["Max-Flow", "Deterministic", "O(V\u00b2 E\u00b2)", "100%"]],
            col_labels=[Text("Name"), Text("Paradigm"), Text("Complexity"), Text("Certainty")],
            include_outer_lines=True
        ).scale(0.55).shift(DOWN*0.5)
        
        self.play(Write(title))
        self.play(Create(table), run_time=10)
        self.wait(10)
        
        final_msg = Text("Thank you for exploring Approximation Algorithms with us.", 
                         font_size=28, color=NODE_COLOR).to_edge(DOWN)
        self.play(FadeIn(final_msg))
        self.wait(10)
