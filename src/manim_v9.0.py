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

class MinCutV9(Scene):
    def construct(self):
        # 0. Introduction
        self.intro_credits()
        
        # 1. Foundations (Basics)
        self.basics_chapter_with_icons()
        self.basics_graph_spatial_fix()
        
        # 2. Problem Statement
        self.problem_statement_deep_dive()
        
        # 3. Algorithm 1: Karger's Randomized Contraction
        self.kargers_logic_explained()
        self.kargers_mechanics_run()
        
        # 4. Karger's Dry Runs (Cases)
        self.dry_run_best_case_v9()
        self.dry_run_worst_case_v9()
        self.dry_run_medium_case_v9()
        
        # 5. Algorithm 2: Karger-Stein (Recursive)
        self.karger_stein_theory()
        self.karger_stein_recursive_tree()
        
        # 6. Algorithm 3: Stoer-Wagner (Deterministic)
        self.stoer_wagner_theory()
        self.stoer_wagner_phase_animation()
        
        # 7. Algorithm 4: Max-Flow Duality
        self.max_flow_theory()
        self.max_flow_pipeline_animation()
        
        # 8. Conclusion
        self.final_compendium_table()

    # --- HELPERS ---
    def slow_text_scene_icons(self, lines, title=None, delay=5):
        self.clear()
        if title:
            t = Text(title, color=ACTIVE_COLOR, font_size=42).to_edge(UP, buff=0.8)
            self.play(Write(t))
            self.wait(1)
        
        vgroup = VGroup()
        for line in lines:
            # Bullet with Arrow Icon
            arrow_icon = MathTex("\\rightarrow", color=ACTIVE_COLOR, font_size=32)
            content = Text(line, font_size=26, color=TEXT_COLOR)
            item = VGroup(arrow_icon, content).arrange(RIGHT, buff=0.3)
            vgroup.add(item)
            
        vgroup.arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        if title: vgroup.next_to(t, DOWN, buff=0.8)
        else: vgroup.move_to(ORIGIN)

        for item in vgroup:
            self.play(FadeIn(item, shift=RIGHT), run_time=2)
            self.wait(2)
        
        self.wait(delay)
        self.play(FadeOut(vgroup))
        if title: self.play(FadeOut(t))

    # --- CHAPTERS ---
    def intro_credits(self):
        title = Text("IT584: Approximation Algorithm", color=NODE_COLOR, font_size=48)
        subtitle = Text("The Definitive Min-Cut Compendium (v9.0)", font_size=34)
        group = VGroup(title, subtitle).arrange(DOWN, buff=0.6)
        self.play(Write(group), run_time=4)
        self.wait(2)
        self.play(FadeOut(group))

        names = VGroup(
            Text("Student 1: Nilesh Mori (202301473)", font_size=30),
            Text("Student 2: Harsh Maheriya (202301470)", font_size=30),
            Text("Under the Guidance of: Prof. Rachit Chaya", font_size=30, color=ACTIVE_COLOR)
        ).arrange(DOWN, buff=0.5)
        self.play(FadeIn(names, shift=UP), run_time=3)
        self.wait(4)
        self.play(FadeOut(names))

    def basics_chapter_with_icons(self):
        self.slow_text_scene_icons([
            "A Graph G is defined as a pair (V, E).",
            "Vertices (V): Discrete points in space.",
            "Edges (E): Connections between vertices.",
            "Degree: The number of edges connected to a node.",
            "Multigraph: Multiple edges between the same two nodes."
        ], title="Chapter 1: The Foundations")

    def basics_graph_spatial_fix(self):
        self.clear()
        nodes = [1, 2, 3, 4, 5, 6]
        edges = [(1,2), (2,3), (3,4), (4,5), (5,6), (6,1), (1,3), (2,5)]
        g = Graph(nodes, edges, layout="circular", labels=True,
                  vertex_config={"radius": 0.35, "color": NODE_COLOR},
                  edge_config={"stroke_color": EDGE_COLOR, "stroke_width": 5}).scale(2.2)
        
        self.play(Create(g), run_time=8)
        self.wait(2)

        # ARROWS pointing to parts
        arr_node = Arrow(start=LEFT*5 + UP*2, end=g.vertices[1].get_center(), color=ACTIVE_COLOR)
        lbl_node = Text("The Vertex", font_size=22).next_to(arr_node, LEFT)
        self.play(Create(arr_node), Write(lbl_node), Indicate(g.vertices[1]))
        self.wait(3)

        arr_edge = Arrow(start=RIGHT*5 + DOWN*2, end=g.edges[(1,2)].get_center(), color=ACTIVE_COLOR)
        lbl_edge = Text("The Edge", font_size=22).next_to(arr_edge, RIGHT)
        self.play(Create(arr_edge), Write(lbl_edge))
        self.play(g.edges[(1,2)].animate.set_color(ACTIVE_COLOR))
        self.wait(4)
        
        self.play(FadeOut(g, arr_node, lbl_node, arr_edge, lbl_edge))

    def problem_statement_deep_dive(self):
        self.slow_text_scene_icons([
            "What is a 'Global Minimum Cut'?",
            "Unlike S-T Cuts, there is no fixed source or sink.",
            "We want to split the entire graph into two pieces.",
            "The cost is the count of edges cut by the partition.",
            "Our goal: Minimize this cost with high efficiency."
        ], title="Chapter 2: The Problem Statement")

    def kargers_logic_explained(self):
        self.slow_text_scene_icons([
            "Karger's approach: Randomized Edge Contraction.",
            "If we pick an edge (u, v) and merge them...",
            "...and repeat until only 2 super-nodes remain...",
            "...the remaining edges form a valid cut.",
            "Intuition: Min-cut edges are RARE, so we probably won't pick them."
        ], title="Algorithm 1: Karger's Contraction")

    def kargers_mechanics_run(self):
        self.clear()
        nodes = [1, 2, 3, 4]
        edges = [(1,2), (2,3), (3,4), (4,1), (1,3)]
        g = Graph(nodes, edges, layout="circular", labels=True,
                  vertex_config={"radius": 0.4, "color": NODE_COLOR}).scale(1.8)
        
        log_box = RoundedRectangle(height=2, width=5, color=ACTIVE_COLOR, fill_opacity=0.1).to_corner(DR)
        log_title = Text("Contraction Log", font_size=20, color=ACTIVE_COLOR).next_to(log_box, UP, buff=0.1)
        self.add(log_box, log_title)

        self.play(Create(g), run_time=6)
        self.wait(2)

        # STEP 1
        msg = Text("Action: Picking random edge (1,2)", font_size=18).move_to(log_box.get_center())
        self.play(Write(msg))
        self.play(g.edges[(1,2)].animate.set_color(ACTIVE_COLOR), run_time=2)
        self.wait(2)
        
        msg2 = Text("Merging 2 into 1...\nParallel edges are kept.", font_size=18).move_to(log_box.get_center())
        self.play(ReplacementTransform(msg, msg2))
        self.play(g.vertices[2].animate.move_to(g.vertices[1]), run_time=4)
        self.wait(2)
        
        self.play(FadeOut(g, log_box, log_title, msg2))

    def dry_run_best_case_v9(self):
        self.slow_text_scene_icons([
            "Best Case: The Dumbbell Graph.",
            "Consists of two dense Cliques (clusters).",
            "Internal edges in cliques = ~n\u00b2 / 4.",
            "Min-cut bridge edges = Exactly 1.",
            "The probability of picking the bridge is near zero."
        ], title="Analysis: Best Case Scenario")

        self.clear()
        # Optimized full-screen positioning
        pos = {
            1: [-5, 2, 0], 2: [-6, 0, 0], 3: [-5, -2, 0], 4: [-3.5, -1, 0], 5: [-3.5, 1, 0],
            6: [5, 2, 0], 7: [6, 0, 0], 8: [5, -2, 0], 9: [3.5, -1, 0], 10: [3.5, 1, 0]
        }
        nodes = list(range(1, 11))
        edges = [(1,2),(2,3),(3,4),(4,5),(5,1),(1,3),(2,4),(3,5),(1,4),
                 (6,7),(7,8),(8,9),(9,10),(10,6),(6,8),(7,9),(8,10),(6,9),
                 (5,10)] # The BRIDGE
        
        g = Graph(nodes, edges, layout=pos, labels=True,
                  vertex_config={"radius": 0.35, "color": NODE_COLOR}).scale(0.9)
        
        self.play(Create(g), run_time=12)
        self.wait(3)
        
        bridge = g.edges[(5,10)]
        self.play(bridge.animate.set_color(GOLD).set_stroke(width=12))
        self.wait(2)
        
        t = Text("High Internal Density shields the Min-Cut bridge.", font_size=28, color=GOLD).to_edge(DOWN, buff=1)
        self.play(Write(t))
        self.wait(8)
        self.play(FadeOut(g, t))

    def dry_run_worst_case_v9(self):
        self.slow_text_scene_icons([
            "Worst Case: The Cycle Graph.",
            "Uniform connectivity throughout the ring.",
            "Probability of picking a min-cut edge is 2/n.",
            "As we contract, the probability of failure stays high.",
            "Karger's often fails here without repetitions."
        ], title="Analysis: Worst Case Scenario")

        self.clear()
        n = 10
        g = Graph(list(range(n)), list(nx.cycle_graph(n).edges()), 
                  layout="circular", labels=True,
                  vertex_config={"radius": 0.4, "color": NODE_COLOR}).scale(2.2)
        
        self.play(Create(g), run_time=10)
        self.wait(3)
        
        comment = Text("Each contraction is equally likely to kill the cut.", font_size=26, color=ALERT_COLOR).to_edge(DOWN)
        self.play(Write(comment))
        self.wait(8)
        self.play(FadeOut(g, comment))

    def dry_run_medium_case_v9(self):
        self.slow_text_scene_icons([
            "Medium Case: Random Graph G(n, p).",
            "This models standard real-world networks.",
            "Success probability is balanced.",
            "Visualizing a 15-node graph with optimized spatial scaling."
        ], title="Analysis: Medium Case Scenario")

        self.clear()
        G_mid = nx.gnp_random_graph(15, 0.3, seed=42)
        # Spatial optimization: Smaller nodes (radius 0.2)
        g = Graph(list(G_mid.nodes()), list(G_mid.edges()), layout="spring", labels=True,
                  vertex_config={"radius": 0.2, "color": NODE_COLOR},
                  edge_config={"stroke_color": EDGE_COLOR, "stroke_width": 2}).scale(2.2)
        
        self.play(Create(g), run_time=10)
        self.wait(5)
        
        msg = Text("15 Nodes, 30+ Edges. Complexity handled with node scaling.", font_size=24).to_edge(DOWN)
        self.play(Write(msg))
        self.wait(8)
        self.play(FadeOut(g, msg))

    def karger_stein_theory(self):
        self.slow_text_scene_icons([
            "Karger-Stein: Recursive Contraction.",
            "The Problem: Karger's becomes very risky at the end.",
            "The Solution: Contract until n/\u221A2 nodes.",
            "Then, fork the process into TWO independent trials.",
            "This recursive branching drastically boosts success."
        ], title="Algorithm 2: Karger-Stein")

    def karger_stein_recursive_tree(self):
        self.clear()
        title = Text("The Recursion Tree", color=ACTIVE_COLOR).to_edge(UP)
        self.play(Write(title))
        
        # Visualizing a tree structure
        root = Dot(UP*2, color=NODE_COLOR, radius=0.2)
        l1 = Dot(LEFT*2 + UP*0, color=NODE_COLOR, radius=0.2)
        r1 = Dot(RIGHT*2 + UP*0, color=NODE_COLOR, radius=0.2)
        
        l2a = Dot(LEFT*3 + DOWN*2, color=NODE_COLOR, radius=0.2)
        l2b = Dot(LEFT*1 + DOWN*2, color=NODE_COLOR, radius=0.2)
        r2a = Dot(RIGHT*1 + DOWN*2, color=NODE_COLOR, radius=0.2)
        r2b = Dot(RIGHT*3 + DOWN*2, color=NODE_COLOR, radius=0.2)

        lines = [Line(root, l1), Line(root, r1),
                 Line(l1, l2a), Line(l1, l2b),
                 Line(r1, r2a), Line(r1, r2b)]
        
        for dot in [root, l1, r1, l2a, l2b, r2a, r2b]:
            self.play(FadeIn(dot), run_time=0.5)
        for line in lines:
            self.play(Create(line), run_time=0.5)
            
        self.wait(2)
        note = Text("Each node represents a partially contracted graph.", font_size=24).to_edge(DOWN)
        self.play(Write(note))
        self.wait(6)
        self.play(FadeOut(VGroup(root, l1, r1, l2a, l2b, r2a, r2b, *lines, note, title)))

    def stoer_wagner_theory(self):
        self.slow_text_scene_icons([
            "Stoer-Wagner: The Deterministic Champion.",
            "It does NOT use flows or randomness.",
            "It uses 'Maximum Adjacency Search'.",
            "Vertices are merged based on their cumulative edge weights.",
            "Guarantee: 100% correct Global Min-Cut every time."
        ], title="Algorithm 3: Stoer-Wagner")

    def stoer_wagner_phase_animation(self):
        self.clear()
        # 5 node weighted graph
        nodes = [1,2,3,4,5]
        edges = [(1,2),(2,3),(3,4),(4,5),(5,1),(1,3)]
        pos = {1: [0, 2, 0], 2: [-3, 0, 0], 3: [-1.5, -2, 0], 4: [1.5, -2, 0], 5: [3, 0, 0]}
        g = Graph(nodes, edges, layout=pos, labels=True,
                  vertex_config={"radius": 0.4, "color": NODE_COLOR}).scale(1.2)
        
        self.play(Create(g), run_time=6)
        
        # Show weights
        weights = VGroup(
            Text("10", font_size=18).next_to(g.edges[(1,2)], LEFT),
            Text("2", font_size=18).next_to(g.edges[(2,3)], DOWN),
            Text("5", font_size=18).next_to(g.edges[(1,3)], RIGHT)
        )
        self.play(FadeIn(weights))
        self.wait(3)
        
        step_text = Text("Greedily adding node with max cumulative weight...", font_size=22).to_edge(DOWN)
        self.play(Write(step_text))
        self.play(g.vertices[2].animate.set_color(ACTIVE_COLOR), g.edges[(1,2)].animate.set_color(ACTIVE_COLOR))
        self.wait(5)
        self.play(FadeOut(g, weights, step_text))

    def max_flow_theory(self):
        self.slow_text_scene_icons([
            "Ford-Fulkerson: The Flow-Based Approach.",
            "Principle: Max Flow = Min Cut.",
            "Constraint: Requires a SOURCE and a SINK.",
            "To find a global cut, we repeat for all node pairs.",
            "Powerful for capacity-based problems."
        ], title="Algorithm 4: Max-Flow Min-Cut")

    def max_flow_pipeline_animation(self):
        self.clear()
        # S and T nodes
        s = LabeledDot(Text("S"), radius=0.4, color=ACTIVE_COLOR).shift(LEFT*4)
        t = LabeledDot(Text("T"), radius=0.4, color=ALERT_COLOR).shift(RIGHT*4)
        pipe = Line(s.get_center(), t.get_center(), stroke_width=20, color=EDGE_COLOR)
        
        self.play(FadeIn(s, t))
        self.play(Create(pipe))
        self.wait(2)
        
        # Animate "water" flow
        flow = Line(s.get_center(), ORIGIN, stroke_width=20, color=BLUE)
        self.play(Create(flow), run_time=3)
        
        warning = Text("Bottleneck detected! Flow is limited by min-cut.", font_size=24, color=ALERT_COLOR).to_edge(DOWN)
        self.play(Write(warning))
        self.wait(6)
        self.play(FadeOut(s, t, pipe, flow, warning))

    def final_compendium_table(self):
        self.clear()
        title = Text("The Min-Cut Compendium Summary", color=ACTIVE_COLOR).to_edge(UP)
        table = Table(
            [["Karger", "Randomized", "O(V\u00b2 E)", "Low (Repetition needed)"],
             ["Karger-Stein", "Recursive", "O(V\u00b2 log\u00b3 V)", "High (Success \u03a9(1/log V))"],
             ["Stoer-Wagner", "Deter.", "O(VE + V\u00b2 log V)", "100% (Guaranteed)"],
             ["Max-Flow", "Flow", "O(V\u00b2 E\u00b2)", "100% (Requires S-T pairs)"]],
            col_labels=[Text("Name"), Text("Type"), Text("Complexity"), Text("Success Rate")],
            include_outer_lines=True
        ).scale(0.55).shift(DOWN*0.5)
        
        self.play(Write(title))
        self.play(Create(table), run_time=10)
        self.wait(8)
        
        final = Text("Approximation: Trading absolute certainty for massive efficiency.", 
                     font_size=28, color=NODE_COLOR).to_edge(DOWN)
        self.play(FadeIn(final))
        self.wait(10)
