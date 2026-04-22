from manim import *
import networkx as nx
import random
import numpy as np

# --- CONFIGURATION ---
config.background_color = "#000000"
config.frame_width = 16
config.frame_height = 9

# --- DESIGN SYSTEM ---
NODE_COLOR = "#58A6FF"   # SOFT BLUE
EDGE_COLOR = "#30363D"   # DARK GREY
ACTIVE_COLOR = "#F2CC60" # GOLD
ALERT_COLOR = "#FF7B72"  # CRIMSON
TEXT_COLOR = "#E6EDF3"   # OFF WHITE
BG_BOX_COLOR = "#161B22" # SLIGHTLY LIGHTER BLACK

class MinCutDefinitive(Scene):
    def construct(self):
        # --- PART 1: INTRO & BASICS ---
        self.scene_intro_credits()
        self.scene_graph_primitives()
        
        # --- PART 2: THE PROBLEM ---
        self.scene_problem_statement_math()
        
        # --- PART 3: KARGER'S MECHANISM ---
        self.scene_kargers_rules_logic()
        self.scene_kargers_basic_dry_run()
        
        # --- PART 4: BEST CASE (DUMBBELL) ---
        self.scene_best_case_analysis()
        
        # --- PART 5: WORST CASE (CYCLE) ---
        self.scene_worst_case_analysis()
        
        # --- PART 6: MEDIUM CASE (RANDOM) ---
        self.scene_medium_case_analysis()
        
        # --- PART 7: RECURSIVE (KARGER-STEIN) ---
        self.scene_karger_stein_recursive()
        
        # --- PART 8: DETERMINISTIC (STOER-WAGNER) ---
        self.scene_stoer_wagner_deterministic()
        
        # --- PART 9: FLOW-BASED (MAX-FLOW) ---
        self.scene_max_flow_duality()
        
        # --- PART 10: CONCLUSION ---
        self.scene_final_comparison_table()

    # --- HELPERS ---
    def show_full_text_slide(self, lines, title=None, delay=6):
        self.clear()
        if title:
            header = Text(title, color=ACTIVE_COLOR, font_size=44).to_edge(UP, buff=1)
            underline = Line(LEFT*6, RIGHT*6, color=ACTIVE_COLOR).next_to(header, DOWN)
            self.play(Write(header), Create(underline))
            self.wait(1)
        
        vgroup = VGroup()
        for line in lines:
            # Multi-algorithm style: Bullet point icon
            icon = MathTex("\\Rightarrow", color=NODE_COLOR, font_size=32)
            content = Text(line, font_size=28, color=TEXT_COLOR, line_spacing=1.5)
            item = VGroup(icon, content).arrange(RIGHT, buff=0.4)
            vgroup.add(item)
            
        vgroup.arrange(DOWN, aligned_edge=LEFT, buff=0.6)
        if title: vgroup.next_to(underline, DOWN, buff=1)
        else: vgroup.move_to(ORIGIN)

        for item in vgroup:
            self.play(FadeIn(item, shift=RIGHT), run_time=2.5)
            self.wait(1.5)
        
        self.wait(delay)
        self.play(FadeOut(vgroup))
        if title: self.play(FadeOut(header), FadeOut(underline))

    def show_formula_slide(self, formula_tex, expl_lines, title="Mathematical Model"):
        self.clear()
        header = Text(title, color=MATH_COLOR if 'MATH_COLOR' in globals() else ACTIVE_COLOR, font_size=40).to_edge(UP, buff=0.8)
        self.play(Write(header))
        
        f_box = MathTex(formula_tex, font_size=60, color=ACTIVE_COLOR).move_to(UP*0.5)
        self.play(Write(f_box), run_time=4)
        self.wait(2)
        
        expl = VGroup(*[Text(line, font_size=24, color=TEXT_COLOR) for line in expl_lines]).arrange(DOWN, buff=0.3).next_to(f_box, DOWN, buff=1.2)
        self.play(FadeIn(expl))
        self.wait(8)
        self.play(FadeOut(header), FadeOut(f_box), FadeOut(expl))

    # --- CHAPTER IMPLEMENTATIONS ---

    def scene_intro_credits(self):
        title = Text("IT584: Approximation Algorithm", color=NODE_COLOR, font_size=52)
        subtitle = Text("The Definitive Min-Cut Compendium", font_size=36)
        line = Line(LEFT*5, RIGHT*5, color=EDGE_COLOR).next_to(subtitle, DOWN)
        
        grp = VGroup(title, subtitle, line).arrange(DOWN, buff=0.5)
        self.play(FadeIn(grp, shift=UP), run_time=4)
        self.wait(3)
        self.play(FadeOut(grp))

        credits = VGroup(
            Text("Presented By:", color=ACTIVE_COLOR, font_size=32),
            Text("Nilesh Mori (202301473)", font_size=28),
            Text("Harsh Maheriya (202301470)", font_size=28),
            Text("Under the Guidance of:", color=ACTIVE_COLOR, font_size=32),
            Text("Prof. Rachit Chaya", font_size=28)
        ).arrange(DOWN, buff=0.4)
        self.play(FadeIn(credits, scale=1.2), run_time=4)
        self.wait(5)
        self.play(FadeOut(credits))

    def scene_graph_primitives(self):
        self.show_full_text_slide([
            "Before we merge, we must define the primitives.",
            "A Graph is a structure G = (V, E).",
            "V stands for Vertices (or Nodes).",
            "E stands for Edges (the Connections).",
            "Multigraphs allow multiple edges between same nodes."
        ], title="Part 1: Graph Foundations")

        self.clear()
        nodes = [1, 2, 3, 4]
        edges = [(1,2), (2,3), (3,4), (4,1)]
        g = Graph(nodes, edges, layout="circular", labels=True,
                  vertex_config={"radius": 0.5, "color": NODE_COLOR},
                  edge_config={"stroke_color": EDGE_COLOR, "stroke_width": 6}).scale(2.5)
        
        self.play(Create(g), run_time=10) # 0.5x speed
        self.wait(2)

        # ARROWS
        arr1 = Arrow(start=LEFT*5 + UP*3, end=g.vertices[1].get_center(), color=ACTIVE_COLOR)
        lbl1 = Text("Vertex: An atomic unit", font_size=24, color=ACTIVE_COLOR).next_to(arr1, LEFT)
        self.play(Create(arr1), Write(lbl1))
        self.play(Indicate(g.vertices[1]))
        self.wait(4)

        arr2 = Arrow(start=RIGHT*5 + DOWN*3, end=g.edges[(2,3)].get_center(), color=ACTIVE_COLOR)
        lbl2 = Text("Edge: A pairwise relationship", font_size=24, color=ACTIVE_COLOR).next_to(arr2, RIGHT)
        self.play(Create(arr2), Write(lbl2))
        self.play(g.edges[(2,3)].animate.set_color(ACTIVE_COLOR))
        self.wait(4)

        # MULTI-EDGE
        start_pt = g.vertices[3].get_center()
        end_pt = g.vertices[4].get_center()
        dist = np.linalg.norm(start_pt - end_pt)
        arc = ArcBetweenPoints(start_pt, end_pt, radius=dist, color=ALERT_COLOR)
        self.play(Create(arc), run_time=3)
        multi_lbl = Text("Multiedge: Crucial for Contraction", font_size=24, color=ALERT_COLOR).to_edge(DOWN, buff=0.5)
        self.play(Write(multi_lbl))
        self.wait(6)
        self.play(FadeOut(VGroup(g, arr1, lbl1, arr2, lbl2, arc, multi_lbl)))

    def scene_problem_statement_math(self):
        self.show_full_text_slide([
            "A 'Cut' is a partition of nodes into two sets: S and V-S.",
            "The sets must be non-empty.",
            "Crossing edges connect a node in S to a node in V-S.",
            "A Global Minimum Cut is the partition with the smallest count."
        ], title="Part 2: The Problem Statement")

        self.show_formula_slide(
            "\\min_{S \\subset V, S \\neq \\emptyset} | \\delta(S) |",
            ["Where \\delta(S) is the set of edges crossing the partition.",
             "Objective: Split the graph with minimum effort."]
        )

    def scene_kargers_rules_logic(self):
        self.show_full_text_slide([
            "Karger's Algorithm uses Randomized Edge Contraction.",
            "Rule 1: Pick an edge (u, v) uniformly at random.",
            "Rule 2: Merge nodes u and v into one 'Super-node'.",
            "Rule 3: Delete all self-loops (internal edges).",
            "Rule 4: KEEP parallel edges (external connectivity).",
            "Loop: Repeat until only TWO super-nodes remain."
        ], title="Part 3: Karger's Contraction Rules")

    def scene_kargers_basic_dry_run(self):
        self.clear()
        nodes = [1, 2, 3, 4]
        edges = [(1,2), (2,3), (3,4), (4,1), (1,3)]
        g = Graph(nodes, edges, layout="circular", labels=True,
                  vertex_config={"radius": 0.4, "color": NODE_COLOR}).scale(2)
        
        # EXPLANATION BOX (Fixed spatial position)
        expl_box = RoundedRectangle(height=2.5, width=6, color=ACTIVE_COLOR, fill_opacity=0.1).to_edge(UP, buff=0.5)
        self.add(expl_box)
        
        self.play(Create(g), run_time=6)
        self.wait(2)

        # STEP 1
        t1 = Text("Step 1: Randomly selecting edge (1,2)", font_size=20).move_to(expl_box.get_center())
        self.play(Write(t1))
        self.play(g.edges[(1,2)].animate.set_color(ACTIVE_COLOR).set_stroke(width=10))
        self.wait(3)

        t2 = Text("Merging 2 into 1...\nEdges (2,3) redirected to (1,3).", font_size=20).move_to(expl_box.get_center())
        self.play(ReplacementTransform(t1, t2))
        self.play(g.vertices[2].animate.move_to(g.vertices[1]), run_time=5)
        self.wait(2)

        t3 = Text("Rule 3: Self-loop (1,2) is removed.\nRule 4: Multiple edges to 3 are kept.", font_size=20).move_to(expl_box.get_center())
        self.play(ReplacementTransform(t2, t3))
        self.play(FadeOut(g.edges[(1,2)]))
        self.wait(5)

        self.play(FadeOut(g), FadeOut(expl_box), FadeOut(t3))

    def scene_best_case_analysis(self):
        self.show_full_text_slide([
            "Case Analysis: The Optimal Scenario (Dumbbell).",
            "Cliques (complete subgraphs) have O(n\u00b2) edges.",
            "The bridge connecting them is only 1 edge.",
            "Karger's almost always hits internal clique edges first.",
            "Success probability is nearly 100% in a single run."
        ], title="Part 4: The Best Case")

        self.clear()
        # MANUAL COORDINATES FOR FULL CANVAS
        pos = {
            1: [-5, 2, 0], 2: [-6.5, 0, 0], 3: [-5, -2, 0], 4: [-3, -1, 0], 5: [-3, 1, 0], # Left Clique
            6: [5, 2, 0], 7: [6.5, 0, 0], 8: [5, -2, 0], 9: [3, -1, 0], 10: [3, 1, 0]      # Right Clique
        }
        nodes = list(range(1, 11))
        edges = [(1,2),(2,3),(3,1),(4,5),(5,1),(1,3),(2,4),(3,5),(1,4),
                 (6,7),(7,8),(8,6),(9,10),(10,6),(6,8),(7,9),(8,10),(6,9),
                 (5,10)] # Bridge
        
        g = Graph(nodes, edges, layout=pos, labels=True,
                  vertex_config={"radius": 0.4, "color": NODE_COLOR}).scale(1)
        
        self.play(Create(g), run_time=12)
        self.wait(3)

        bridge = g.edges[(5,10)]
        self.play(bridge.animate.set_color(GOLD).set_stroke(width=12))
        lbl = Text("THE CRITICAL BRIDGE", color=GOLD, font_size=24).next_to(bridge, UP)
        self.play(Write(lbl))
        self.wait(5)
        
        note = Text("Picking any of the 40+ internal edges is safe.\nProbability of failure is only 1 / 41.", 
                    font_size=26, color=TEXT_COLOR).to_edge(DOWN, buff=0.8)
        self.play(FadeIn(note))
        self.wait(10)
        self.play(FadeOut(VGroup(g, lbl, note)))

    def scene_worst_case_analysis(self):
        self.show_full_text_slide([
            "Case Analysis: The Worst Scenario (Cycle C_n).",
            "Uniform connectivity: Every node has degree 2.",
            "Picking ANY edge is part of a potential min-cut.",
            "The probability of survival drops like a rock.",
            "This graph hits the lower bound: 2 / n(n-1)."
        ], title="Part 5: The Worst Case")

        self.show_formula_slide(
            "P(\\text{Success}) \\ge \\prod_{i=0}^{n-3} \\left( 1 - \\frac{2}{n-i} \\right) = \\frac{2}{n(n-1)}",
            ["At each step, we must NOT pick one of the 2 min-cut edges.",
             "The telescoping product proves the probability bound."]
        )

        self.clear()
        n = 10
        g = Graph(list(range(n)), list(nx.cycle_graph(n).edges()), 
                  layout="circular", labels=True,
                  vertex_config={"radius": 0.45, "color": NODE_COLOR}).scale(2.4)
        self.play(Create(g), run_time=10)
        self.wait(4)
        
        txt = Text(" Fragile Structure: Any random pick is dangerous.", color=ALERT_COLOR, font_size=32).to_edge(DOWN)
        self.play(Write(txt))
        self.wait(8)
        self.play(FadeOut(g), FadeOut(txt))

    def scene_medium_case_analysis(self):
        self.show_full_text_slide([
            "Medium Case: Random Graph G(n, p).",
            "This models real-world community networks.",
            "Spatial Fix: We use smaller nodes for 15+ vertices.",
            "Shows balanced density and unpredictable bottlenecks."
        ], title="Part 6: The Medium Case")

        self.clear()
        G = nx.gnp_random_graph(15, 0.25, seed=42)
        g = Graph(list(G.nodes()), list(G.edges()), layout="spring", labels=True,
                  vertex_config={"radius": 0.2, "color": NODE_COLOR},
                  edge_config={"stroke_width": 2}).scale(2.2)
        
        self.play(Create(g), run_time=10)
        self.wait(10)
        self.play(FadeOut(g))

    def scene_karger_stein_recursive(self):
        self.show_full_text_slide([
            "Karger's is too slow: $O(n^2 \log n)$ repetitions needed.",
            "Karger-Stein improves this with a RECURSIVE approach.",
            "Principle: Branching at the most dangerous point.",
            "Contract to $n / \\sqrt{2}$, then duplicate effort."
        ], title="Part 7: Karger-Stein Evolution")

        # TREE ANIMATION
        self.clear()
        t = Text("Recursive Branching Tree", color=ACTIVE_COLOR).to_edge(UP)
        root = Dot(UP*2, color=NODE_COLOR)
        l1, r1 = Dot(UP*0 + LEFT*2), Dot(UP*0 + RIGHT*2)
        l2a, l2b = Dot(DOWN*2 + LEFT*3), Dot(DOWN*2 + LEFT*1)
        r2a, r2b = Dot(DOWN*2 + RIGHT*1), Dot(DOWN*2 + RIGHT*3)
        
        lines = [Line(root, l1), Line(root, r1), Line(l1, l2a), Line(l1, l2b), Line(r1, r2a), Line(r1, r2b)]
        
        self.play(Write(t))
        self.play(FadeIn(root))
        self.play(Create(lines[0]), Create(lines[1]), FadeIn(l1), FadeIn(r1), run_time=4)
        self.play(*[Create(l) for l in lines[2:]], *[FadeIn(d) for d in [l2a, l2b, r2a, r2b]], run_time=4)
        
        msg = Text("Success probability boosted to \u03a9(1 / log n).", font_size=28, color=ACTIVE_COLOR).to_edge(DOWN)
        self.play(Write(msg))
        self.wait(8)
        self.play(FadeOut(VGroup(t, root, l1, r1, l2a, l2b, r2a, r2b, *lines, msg)))

    def scene_stoer_wagner_deterministic(self):
        self.show_full_text_slide([
            "Deterministic Alternative: Stoer-Wagner.",
            "Does not use randomness. Guaranteed 100% correct.",
            "Based on 'Minimum Cut Phases'.",
            "Greedily merges nodes with Maximum Adjacency."
        ], title="Part 8: Stoer-Wagner (Deterministic)")

        self.clear()
        nodes = [1, 2, 3]
        edges = [(1,2), (2,3), (1,3)]
        g = Graph(nodes, edges, layout="circular", labels=True,
                  vertex_config={"radius": 0.5, "color": NODE_COLOR}).scale(1.5)
        self.play(Create(g), run_time=6)
        
        w1 = Text("12", color=GOLD, font_size=24).next_to(g.edges[(1,2)], UP)
        w2 = Text("5", color=GOLD, font_size=24).next_to(g.edges[(2,3)], RIGHT)
        self.play(FadeIn(w1), FadeIn(w2))
        self.wait(3)
        
        act = Text("Node 2 is Most Tightly Connected to 1.\nMerging Node 2...", font_size=24).to_edge(DOWN)
        self.play(Write(act))
        self.play(g.vertices[2].animate.move_to(g.vertices[1]), run_time=4)
        self.wait(6)
        self.play(FadeOut(VGroup(g, w1, w2, act)))

    def scene_max_flow_duality(self):
        self.show_full_text_slide([
            "Max-Flow Min-Cut Theorem.",
            "The capacity of the min-cut equals the max flow.",
            "Requires a fixed SOURCE (S) and SINK (T).",
            "Running this n-1 times gives the Global Min-Cut."
        ], title="Part 9: Max-Flow Duality")

        self.clear()
        s = LabeledDot(Text("S"), color=ACTIVE_COLOR).shift(LEFT*5)
        t = LabeledDot(Text("T"), color=ALERT_COLOR).shift(RIGHT*5)
        pipe = Line(s.get_center(), t.get_center(), stroke_width=25, color=EDGE_COLOR)
        self.play(FadeIn(s, t), Create(pipe))
        
        flow = Line(s.get_center(), ORIGIN, stroke_width=25, color=NODE_COLOR)
        self.play(Create(flow), run_time=5)
        
        msg = Text("Bottleneck Detected: This is your Min-Cut.", font_size=28, color=ALERT_COLOR).to_edge(DOWN)
        self.play(Write(msg))
        self.wait(8)
        self.play(FadeOut(VGroup(s, t, pipe, flow, msg)))

    def scene_final_comparison_table(self):
        self.clear()
        header = Text("Final Algorithm Comparison", color=ACTIVE_COLOR).to_edge(UP)
        table = Table(
            [["Karger", "Random", "O(V\u00b2 E)", "Low"],
             ["Karger-Stein", "Recursive", "O(V\u00b2 log\u00b3 V)", "Medium"],
             ["Stoer-Wagner", "Deter.", "O(VE + V\u00b2 log V)", "100%"],
             ["Max-Flow", "Flow", "O(V\u00b2 E\u00b2)", "100%"]],
            col_labels=[Text("Name"), Text("Type"), Text("Complexity"), Text("Success")],
            include_outer_lines=True,
            element_to_mobject_config={"font_size": 20}
        ).scale(0.6).shift(DOWN*0.5)
        
        self.play(Write(header))
        self.play(Create(table), run_time=8)
        self.wait(10)
        
        thanks = Text("Thank you for watching our masterclass.", color=NODE_COLOR, font_size=32).to_edge(DOWN)
        self.play(FadeIn(thanks))
        self.wait(10)
