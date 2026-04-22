import random

import networkx as nx
import numpy as np
from manim import *

# --- THEME & CONFIGURATION ---
config.background_color = "#0D1117"
config.frame_width = 16
config.frame_height = 9

NODE_COLOR = "#58A6FF"
EDGE_COLOR = "#30363D"
ACTIVE_COLOR = "#F2CC60"  # GOLD
ALERT_COLOR = "#FF7B72"  # CRIMSON
SUCCESS_COLOR = "#3FB950"  # GREEN
TEXT_COLOR = "#E6EDF3"


class MinCutV9(Scene):
    def construct(self):
        # UI HUD Group to keep track of speed timings
        self.timing_hud = VGroup()

        # 0. Introduction
        self.intro_credits()

        # 1. Foundations
        self.basics_chapter_with_icons()
        self.basics_graph_spatial_fix()

        # 2. Problem Statement
        self.problem_statement_deep_dive()

        # 3. Algorithm 1: Karger's Randomized Contraction (Proper Dry Run)
        self.kargers_logic_explained()
        self.kargers_proper_dry_run()

        # 4. Karger's Edge Cases (Best, Worst, Average)
        self.dry_run_best_case_v9()
        self.dry_run_worst_case_v9()
        self.dry_run_medium_case_v9()

        # 5. Algorithm 2: Karger-Stein
        self.karger_stein_theory()
        self.karger_stein_recursive_tree()

        # 6. Algorithm 3: Stoer-Wagner
        self.stoer_wagner_theory()
        self.stoer_wagner_phase_animation()

        # 7. Algorithm 4: Max-Flow Duality
        self.max_flow_theory()
        self.max_flow_pipeline_animation()

        # 8. Conclusion
        self.final_compendium_table()

    # --- UI HELPERS ---
    def set_timing_hud(self, speed="1.0x", label="Normal Pacing", color=TEXT_COLOR):
        """Creates an aesthetic timing indicator in the top right to explain algorithm speeds."""
        self.play(FadeOut(self.timing_hud), run_time=0.3)
        self.timing_hud = VGroup()

        icon = MathTex("\\circlearrowright", color=color).scale(0.8)
        speed_text = Text(f"Speed: {speed}", font_size=20, weight=BOLD, color=color)
        desc_text = Text(f"| {label}", font_size=18, color=TEXT_COLOR)

        self.timing_hud.add(icon, speed_text, desc_text).arrange(RIGHT, buff=0.2)

        box = SurroundingRectangle(
            self.timing_hud,
            color=EDGE_COLOR,
            fill_color="#161B22",
            fill_opacity=0.8,
            corner_radius=0.2,
        )
        hud_group = VGroup(box, self.timing_hud).to_corner(UR, buff=0.4)

        self.timing_hud = hud_group
        self.play(FadeIn(self.timing_hud, shift=DOWN), run_time=0.5)

    def slow_text_scene_icons(self, lines, title=None, delay=3):
        self.clear()
        if title:
            t = Text(title, color=ACTIVE_COLOR, font_size=42, weight=BOLD).to_edge(
                UP, buff=0.8
            )
            self.play(Write(t))
            self.wait(0.5)

        vgroup = VGroup()
        for line in lines:
            arrow_icon = MathTex("\\rightarrow", color=ACTIVE_COLOR, font_size=32)
            content = Text(line, font_size=28, color=TEXT_COLOR)
            item = VGroup(arrow_icon, content).arrange(RIGHT, buff=0.4)
            vgroup.add(item)

        vgroup.arrange(DOWN, aligned_edge=LEFT, buff=0.5)
        if title:
            vgroup.next_to(t, DOWN, buff=1)
        else:
            vgroup.move_to(ORIGIN)

        for item in vgroup:
            self.play(FadeIn(item, shift=RIGHT), run_time=1.5)
            self.wait(1)

        self.wait(delay)
        self.play(FadeOut(vgroup))
        if title:
            self.play(FadeOut(t))

    # --- CHAPTERS ---
    def intro_credits(self):
        title = Text(
            "IT584: Approximation Algorithm",
            color=NODE_COLOR,
            font_size=52,
            weight=BOLD,
        )
        subtitle = Text(
            "The Definitive Min-Cut Compendium", font_size=36, color=TEXT_COLOR
        )
        version = Text("v9.0", font_size=20, color=ACTIVE_COLOR).next_to(
            subtitle, RIGHT
        )

        group = VGroup(title, subtitle, version).arrange(DOWN, buff=0.5)
        self.play(Write(title), run_time=2)
        self.play(FadeIn(subtitle, shift=UP), FadeIn(version), run_time=2)
        self.wait(2)
        self.play(FadeOut(group))

        names = VGroup(
            Text("Student 1: Nilesh Mori (202301473)", font_size=32),
            Text("Student 2: Harsh Maheriya (202301470)", font_size=32),
            Text(
                "Under the Guidance of: Prof. Rachit Chaya",
                font_size=32,
                color=ACTIVE_COLOR,
                weight=BOLD,
            ),
        ).arrange(DOWN, buff=0.6)

        self.play(FadeIn(names, shift=UP), run_time=2)
        self.wait(3)
        self.play(FadeOut(names))

    def basics_chapter_with_icons(self):
        self.set_timing_hud("1.0x", "Standard Explanatory Pace")
        self.slow_text_scene_icons(
            [
                "A Graph G is defined as a pair (V, E).",
                "Vertices (V): Discrete points in space.",
                "Edges (E): Connections between vertices.",
                "Degree: The number of edges connected to a node.",
                "Multigraph: Multiple edges between the same two nodes.",
            ],
            title="Chapter 1: The Foundations",
        )

    def basics_graph_spatial_fix(self):
        self.clear()
        self.set_timing_hud(
            "0.7x", "Slightly Slower - Visualizing Graph Anatomy", NODE_COLOR
        )

        # Explicit coordinates to perfectly fit the screen
        pos = {
            1: [-2, 2, 0],
            2: [2, 2, 0],
            3: [3, 0, 0],
            4: [2, -2, 0],
            5: [-2, -2, 0],
            6: [-3, 0, 0],
        }
        nodes = [1, 2, 3, 4, 5, 6]
        edges = [(1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 1), (1, 3), (2, 5), (1, 5)]

        g = Graph(
            nodes,
            edges,
            layout=pos,
            labels=True,
            vertex_config={"radius": 0.4, "color": NODE_COLOR},
            edge_config={"stroke_color": EDGE_COLOR, "stroke_width": 6},
        )

        g.move_to(ORIGIN).scale(1.2)  # Fits perfectly in bounds

        self.play(Create(g), run_time=4)  # 0.7x feeling (slow creation)
        self.wait(1)

        # ARROWS pointing to parts
        arr_node = Arrow(
            start=LEFT * 5 + UP * 2, end=g.vertices[6].get_center(), color=ACTIVE_COLOR
        )
        lbl_node = Text("The Vertex", font_size=28, weight=BOLD).next_to(arr_node, LEFT)
        self.play(
            Create(arr_node),
            Write(lbl_node),
            Indicate(g.vertices[6], color=ACTIVE_COLOR, scale_factor=1.5),
        )
        self.wait(2)

        arr_edge = Arrow(
            start=RIGHT * 5 + DOWN * 2,
            end=g.edges[(3, 4)].get_center(),
            color=ACTIVE_COLOR,
        )
        lbl_edge = Text("The Edge", font_size=28, weight=BOLD).next_to(arr_edge, RIGHT)
        self.play(Create(arr_edge), Write(lbl_edge))
        self.play(g.edges[(3, 4)].animate.set_color(ACTIVE_COLOR).set_stroke(width=10))
        self.wait(3)

        self.play(FadeOut(g, arr_node, lbl_node, arr_edge, lbl_edge))

    def problem_statement_deep_dive(self):
        self.set_timing_hud("1.0x", "Theory Pacing")
        self.slow_text_scene_icons(
            [
                "What is a 'Global Minimum Cut'?",
                "We want to split the entire graph into exactly TWO pieces.",
                "The cost is the count of edges cut by the partition.",
                "Unlike S-T Cuts, there is no fixed source or sink.",
                "Our goal: Minimize this cost with high efficiency.",
            ],
            title="Chapter 2: The Problem Statement",
        )

    def kargers_logic_explained(self):
        self.slow_text_scene_icons(
            [
                "Karger's approach: Randomized Edge Contraction.",
                "1. Pick a completely random edge.",
                "2. Merge its two endpoints into a 'Super-Node'.",
                "3. Repeat until exactly 2 Super-Nodes remain.",
                "4. The remaining edges form our generated cut.",
                "Intuition: Min-cut edges are rare, so we likely won't pick them.",
            ],
            title="Algorithm 1: Karger's Contraction",
        )

    def kargers_proper_dry_run(self):
        self.clear()

        # Step-by-step Dry Run
        title = Text(
            "Proper Dry Run: Karger's Algorithm", color=ACTIVE_COLOR, font_size=36
        ).to_edge(UP)
        self.play(Write(title))

        self.set_timing_hud(
            "0.5x", "Slow Motion - Deep Dive into Mechanics", ACTIVE_COLOR
        )

        # 4-Node Graph Setup
        nodes = ["A", "B", "C", "D"]
        edges = [("A", "B"), ("B", "C"), ("C", "D"), ("D", "A"), ("A", "C")]
        pos = {
            "A": [-2, 1.5, 0],
            "B": [2, 1.5, 0],
            "C": [2, -1.5, 0],
            "D": [-2, -1.5, 0],
        }

        g = Graph(
            nodes,
            edges,
            layout=pos,
            labels=True,
            vertex_config={"radius": 0.4, "color": NODE_COLOR},
            edge_config={"stroke_color": EDGE_COLOR, "stroke_width": 6},
        )

        graph_group = VGroup(g).shift(RIGHT * 3)

        # Left Panel for Code/Logs
        log_box = (
            RoundedRectangle(height=5, width=6, color=EDGE_COLOR, fill_opacity=0.2)
            .to_edge(LEFT, buff=0.5)
            .shift(DOWN * 0.5)
        )
        log_title = Text(
            "Algorithm Execution", font_size=24, color=ACTIVE_COLOR
        ).next_to(log_box, UP)

        self.play(FadeIn(log_box, log_title), Create(graph_group), run_time=3)
        self.wait(1)

        def log_message(text, previous_msg=None):
            msg = Text(text, font_size=20, color=TEXT_COLOR).move_to(
                log_box.get_center()
            )
            if previous_msg:
                self.play(ReplacementTransform(previous_msg, msg), run_time=1)
            else:
                self.play(Write(msg), run_time=1)
            return msg

        # --- STEP 1: Contract A-C ---
        msg1 = log_message("Step 1: Randomly pick edge (A, C)")
        edge_ac = g.edges[("A", "C")]
        self.play(
            edge_ac.animate.set_color(ACTIVE_COLOR).set_stroke(width=12), run_time=1.5
        )
        self.wait(1)

        msg1 = log_message(
            "Contracting A and C into Super-Node 'AC'...\n(Moving C to A)", msg1
        )
        self.play(
            g.vertices["C"].animate.move_to(g.vertices["A"].get_center()), run_time=2.5
        )  # 0.5x speed feel

        # Visual Update to Super Node
        super_label = Text("AC", font_size=20, color=BLACK).move_to(
            g.vertices["A"].get_center()
        )
        self.play(
            FadeOut(edge_ac),
            g.vertices["A"].animate.set_color(SUCCESS_COLOR),
            FadeIn(super_label),
        )
        self.wait(1)

        # --- STEP 2: Contract AC-B ---
        self.set_timing_hud("1.0x", "Normal Speed - Process repeats", SUCCESS_COLOR)
        msg1 = log_message("Step 2: Randomly pick edge (AC, B)", msg1)
        edge_ab = g.edges[("A", "B")]  # Logically A-B, B-C now connect to AC
        edge_bc = g.edges[("B", "C")]

        self.play(
            edge_ab.animate.set_color(ACTIVE_COLOR),
            edge_bc.animate.set_color(ACTIVE_COLOR),
            run_time=1,
        )

        msg1 = log_message("Contracting into Super-Node 'ACB'...", msg1)
        self.play(
            g.vertices["B"].animate.move_to(g.vertices["A"].get_center()), run_time=1.5
        )

        super_label_2 = Text("ACB", font_size=16, color=BLACK).move_to(
            g.vertices["A"].get_center()
        )
        self.play(FadeOut(edge_ab, edge_bc, super_label), FadeIn(super_label_2))
        self.wait(1)

        # --- STEP 3: Final State ---
        msg1 = log_message("Stop! Only 2 Nodes remaining.\n(ACB) and (D)", msg1)
        edge_ad = g.edges[("D", "A")]
        edge_cd = g.edges[("C", "D")]

        self.set_timing_hud("0.5x", "Slowing down - Analyzing Results", ALERT_COLOR)
        self.play(
            edge_ad.animate.set_color(ALERT_COLOR).set_stroke(width=10),
            edge_cd.animate.set_color(ALERT_COLOR).set_stroke(width=10),
            run_time=2,
        )

        msg1 = log_message("The remaining 2 edges form the Cut.\nMin-Cut = 2", msg1)
        self.wait(4)

        self.play(FadeOut(graph_group, log_box, log_title, msg1, title, super_label_2))

    def dry_run_best_case_v9(self):
        self.set_timing_hud("2.0x", "Fast Playback - High density graph", NODE_COLOR)
        self.slow_text_scene_icons(
            [
                "Best Case Scenario: The Dumbbell Graph.",
                "Consists of two dense Cliques (clusters).",
                "Internal edges are abundant (~n\u00b2 / 4).",
                "Min-cut bridge edges = Exactly 1.",
                "The probability of picking the bridge is near zero.",
            ],
            title="Analysis: Best Case",
        )

        self.clear()

        # Perfect mathematical layout for Dumbbell
        pos = {}
        for i in range(1, 6):  # Left Pentagon
            angle = i * (2 * np.pi / 5)
            pos[i] = [-4 + 1.5 * np.cos(angle), 1.5 * np.sin(angle), 0]
        for i in range(6, 11):  # Right Pentagon
            angle = i * (2 * np.pi / 5)
            pos[i] = [4 + 1.5 * np.cos(angle), 1.5 * np.sin(angle), 0]

        nodes = list(range(1, 11))
        # Fully connected left, fully connected right
        edges = (
            [(u, v) for u in range(1, 6) for v in range(u + 1, 6)]
            + [(u, v) for u in range(6, 11) for v in range(u + 1, 11)]
            + [(3, 8)]
        )  # The single BRIDGE

        g = Graph(
            nodes,
            edges,
            layout=pos,
            labels=False,
            vertex_config={"radius": 0.25, "color": NODE_COLOR},
            edge_config={"stroke_color": EDGE_COLOR, "stroke_width": 3},
        )

        self.play(Create(g), run_time=3)  # 2.0x Fast creation
        self.wait(1)

        self.set_timing_hud(
            "0.5x", "Slow Motion - Finding the Needle in the Haystack", ACTIVE_COLOR
        )
        bridge = g.edges[(3, 8)]
        self.play(bridge.animate.set_color(GOLD).set_stroke(width=12), run_time=2)
        self.wait(1)

        t = Text(
            "High Internal Density naturally shields the Min-Cut bridge.",
            font_size=28,
            color=GOLD,
        ).to_edge(DOWN, buff=1)
        self.play(Write(t), run_time=2)
        self.wait(4)
        self.play(FadeOut(g, t))

    def dry_run_worst_case_v9(self):
        self.set_timing_hud("1.0x", "Normal Speed", ALERT_COLOR)
        self.slow_text_scene_icons(
            [
                "Worst Case Scenario: The Cycle Graph.",
                "Uniform connectivity throughout the ring.",
                "Probability of picking a min-cut edge is constantly 2/n.",
                "As we contract, the probability of failure actually stays high.",
                "Karger's algorithm performs poorly here without repetition.",
            ],
            title="Analysis: Worst Case",
        )

        self.clear()
        n = 12
        pos = {
            i: [3 * np.cos(i * 2 * np.pi / n), 3 * np.sin(i * 2 * np.pi / n), 0]
            for i in range(n)
        }
        edges = [(i, (i + 1) % n) for i in range(n)]

        g = Graph(
            list(range(n)),
            edges,
            layout=pos,
            labels=False,
            vertex_config={"radius": 0.3, "color": ALERT_COLOR},
            edge_config={"stroke_color": EDGE_COLOR, "stroke_width": 5},
        )

        self.play(Create(g), run_time=4)
        self.wait(1)

        comment = Text(
            "Every single edge is equally critical. Easy to make a mistake.",
            font_size=26,
            color=ALERT_COLOR,
        ).to_edge(DOWN, buff=1)

        # Highlight a few random edges to show failure
        self.play(Write(comment))
        self.play(
            g.edges[(0, 1)].animate.set_color(ACTIVE_COLOR),
            g.edges[(5, 6)].animate.set_color(ACTIVE_COLOR),
            run_time=1.5,
        )
        self.wait(3)
        self.play(FadeOut(g, comment))

    def dry_run_medium_case_v9(self):
        self.set_timing_hud("2.0x", "Fast Generative Spawning", NODE_COLOR)
        self.slow_text_scene_icons(
            [
                "Average Case: Random Graph G(n, p).",
                "This models standard real-world networks (Internet, Social).",
                "Success probability is balanced.",
                "We handle complexity natively.",
            ],
            title="Analysis: Average Case",
        )

        self.clear()
        G_mid = nx.gnp_random_graph(20, 0.2, seed=42)
        pos = nx.kamada_kawai_layout(G_mid)
        # Convert coordinates to Manim space
        pos = {k: [v[0] * 5, v[1] * 3, 0] for k, v in pos.items()}

        g = Graph(
            list(G_mid.nodes()),
            list(G_mid.edges()),
            layout=pos,
            labels=False,
            vertex_config={"radius": 0.15, "color": NODE_COLOR},
            edge_config={"stroke_color": EDGE_COLOR, "stroke_width": 2},
        )

        self.play(Create(g), run_time=4)  # Looks cool and fast
        self.wait(2)

        msg = Text(
            "20 Nodes, 40+ Edges. Graph properly bound to 16x9 frame.",
            font_size=24,
            color=SUCCESS_COLOR,
        ).to_edge(DOWN, buff=1)
        self.play(Write(msg))
        self.wait(4)
        self.play(FadeOut(g, msg))

    def karger_stein_theory(self):
        self.set_timing_hud("1.0x", "Theory Speed")
        self.slow_text_scene_icons(
            [
                "Karger-Stein: Recursive Contraction.",
                "The Problem: Karger's is safe initially, but very risky at the end.",
                "The Solution: Contract safely until n/\u221a2 nodes remain.",
                "Then, fork the process into TWO independent trials.",
                "This recursive branching drastically boosts success to \u03a9(1/log V).",
            ],
            title="Algorithm 2: Karger-Stein",
        )

    def karger_stein_recursive_tree(self):
        self.clear()
        self.set_timing_hud("2.0x", "Fast Branching Visualization", SUCCESS_COLOR)

        title = Text("The Recursion Tree", color=ACTIVE_COLOR, font_size=36).to_edge(UP)
        self.play(Write(title))

        # Perfect binary tree layout
        def get_tree_pos(depth, max_depth, x_bounds, y):
            if depth == max_depth:
                return []
            nodes = []
            step = (x_bounds[1] - x_bounds[0]) / 3
            left_x = x_bounds[0] + step
            right_x = x_bounds[1] - step

            l_node = Dot([left_x, y, 0], color=NODE_COLOR, radius=0.2)
            r_node = Dot([right_x, y, 0], color=NODE_COLOR, radius=0.2)
            nodes.extend([(l_node, left_x, right_x), (r_node, left_x, right_x)])
            return nodes

        root = Dot([0, 2.5, 0], color=SUCCESS_COLOR, radius=0.25)
        self.play(FadeIn(root))

        # Level 1
        l1 = Dot([-3, 0.5, 0], color=NODE_COLOR, radius=0.2)
        r1 = Dot([3, 0.5, 0], color=NODE_COLOR, radius=0.2)
        self.play(
            Create(Line(root, l1)),
            Create(Line(root, r1)),
            FadeIn(l1),
            FadeIn(r1),
            run_time=1,
        )

        # Level 2
        l2a = Dot([-4.5, -1.5, 0], color=ALERT_COLOR, radius=0.15)
        l2b = Dot([-1.5, -1.5, 0], color=SUCCESS_COLOR, radius=0.15)  # Success node
        r2a = Dot([1.5, -1.5, 0], color=ALERT_COLOR, radius=0.15)
        r2b = Dot([4.5, -1.5, 0], color=ALERT_COLOR, radius=0.15)

        self.play(
            Create(Line(l1, l2a)),
            Create(Line(l1, l2b)),
            Create(Line(r1, r2a)),
            Create(Line(r1, r2b)),
            FadeIn(l2a),
            FadeIn(l2b),
            FadeIn(r2a),
            FadeIn(r2b),
            run_time=1.5,
        )

        note = Text(
            "Parallel branches protect against bad probabilistic rolls.",
            font_size=24,
            color=TEXT_COLOR,
        ).to_edge(DOWN, buff=1)
        self.play(Write(note))
        self.play(Indicate(l2b, color=SUCCESS_COLOR, scale_factor=2), run_time=2)
        self.wait(3)
        self.play(FadeOut(Group(*self.mobjects)))

    def stoer_wagner_theory(self):
        self.set_timing_hud("1.0x", "Theory Speed")
        self.slow_text_scene_icons(
            [
                "Stoer-Wagner: The Deterministic Champion.",
                "It does NOT use max-flows or randomness.",
                "It uses 'Maximum Adjacency Search' (like Prim's MST).",
                "Vertices are tightly merged based on their cumulative edge weights.",
                "Guarantee: 100% correct Global Min-Cut every time.",
            ],
            title="Algorithm 3: Stoer-Wagner",
        )

    def stoer_wagner_phase_animation(self):
        self.clear()
        self.set_timing_hud("0.7x", "Methodical Greed Search", NODE_COLOR)

        title = Text(
            "Maximum Adjacency Search Phase", font_size=36, color=ACTIVE_COLOR
        ).to_edge(UP)
        self.play(Write(title))

        nodes = [1, 2, 3, 4, 5]
        edges = [(1, 2), (2, 3), (3, 4), (4, 5), (5, 1), (1, 3)]
        pos = {
            1: [0, 1.5, 0],
            2: [-3, 0, 0],
            3: [-1.5, -2, 0],
            4: [1.5, -2, 0],
            5: [3, 0, 0],
        }
        g = Graph(
            nodes,
            edges,
            layout=pos,
            labels=True,
            vertex_config={"radius": 0.4, "color": EDGE_COLOR},  # Start dim
            edge_config={"stroke_color": EDGE_COLOR, "stroke_width": 4},
        )

        self.play(Create(g), run_time=2)

        # Show weights
        weights = VGroup(
            Text("10", font_size=20, color=SUCCESS_COLOR).next_to(
                g.edges[(1, 2)], UP * 0.5
            ),
            Text("2", font_size=20).next_to(g.edges[(2, 3)], LEFT * 0.5),
            Text("5", font_size=20, color=ACTIVE_COLOR).next_to(
                g.edges[(1, 3)], RIGHT * 0.5
            ),
        )
        self.play(FadeIn(weights))

        step_text = Text("1. Start with Node 1 in Set A", font_size=24).to_edge(
            DOWN, buff=1
        )
        self.play(Write(step_text), g.vertices[1].animate.set_color(NODE_COLOR))
        self.wait(1.5)

        step_text2 = Text(
            "2. Greedily pull Node 2 (Weight 10 > Weight 5)", font_size=24
        ).to_edge(DOWN, buff=1)
        self.play(ReplacementTransform(step_text, step_text2))

        self.play(
            g.vertices[2].animate.set_color(NODE_COLOR),
            g.edges[(1, 2)].animate.set_color(SUCCESS_COLOR).set_stroke(width=8),
            run_time=2,
        )
        self.wait(3)
        self.play(FadeOut(Group(*self.mobjects)))

    def max_flow_theory(self):
        self.set_timing_hud("1.0x", "Theory Speed")
        self.slow_text_scene_icons(
            [
                "Ford-Fulkerson: The Flow-Based Approach.",
                "Core Principle: Max Flow = Min Cut.",
                "Constraint: Requires a SOURCE (S) and a SINK (T).",
                "To find a global cut, we must repeat for all V-1 pairs.",
                "Highly powerful, but computationally heavy (O(V²E²)).",
            ],
            title="Algorithm 4: Max-Flow Min-Cut",
        )

    def max_flow_pipeline_animation(self):
        self.clear()
        self.set_timing_hud("1.0x", "Fluid Dynamics Animation", "#3FB950")

        title = Text(
            "Max Flow limits = Min Cut bottlenecks", font_size=36, color=ACTIVE_COLOR
        ).to_edge(UP)
        self.play(Write(title))

        s = LabeledDot(Text("S"), radius=0.5, color=NODE_COLOR).shift(LEFT * 5)
        t = LabeledDot(Text("T"), radius=0.5, color=ALERT_COLOR).shift(RIGHT * 5)

        # A thick pipe with a bottleneck
        pipe_left = Line(s.get_center(), LEFT * 1, stroke_width=40, color=EDGE_COLOR)
        bottleneck = Line(LEFT * 1, RIGHT * 1, stroke_width=10, color=EDGE_COLOR)
        pipe_right = Line(RIGHT * 1, t.get_center(), stroke_width=40, color=EDGE_COLOR)

        self.play(FadeIn(s, t))
        self.play(Create(pipe_left), Create(bottleneck), Create(pipe_right))
        self.wait(1)

        # Animate "water" flow using lines
        flow_left = Line(s.get_center(), LEFT * 1, stroke_width=36, color=BLUE)
        flow_bottle = Line(LEFT * 1, RIGHT * 1, stroke_width=6, color=BLUE)
        flow_right = Line(
            RIGHT * 1, t.get_center(), stroke_width=6, color=BLUE
        )  # Output is restricted

        self.play(Create(flow_left), run_time=2)
        self.play(Create(flow_bottle), run_time=1)
        self.play(Create(flow_right), run_time=2)

        warning = Text(
            "The narrowest pipe defines the maximum flow (The Cut)",
            font_size=26,
            color=ACTIVE_COLOR,
        ).to_edge(DOWN, buff=1)
        self.play(Write(warning))

        # Highlight bottleneck
        box = SurroundingRectangle(bottleneck, color=ALERT_COLOR, buff=0.5)
        self.play(Create(box))
        self.wait(4)
        self.play(FadeOut(Group(*self.mobjects)))

    def final_compendium_table(self):
        self.clear()
        self.set_timing_hud("0.5x", "Summary Phase - Digesting Data", ACTIVE_COLOR)

        title = Text(
            "The Min-Cut Compendium Summary",
            color=ACTIVE_COLOR,
            font_size=42,
            weight=BOLD,
        ).to_edge(UP, buff=0.5)

        table = (
            Table(
                [
                    ["Karger's", "Randomized", "O(V² E)", "Low (Needs Repeat)"],
                    ["Karger-Stein", "Recursive", "O(V² log³ V)", "High (Ω(1/log V))"],
                    [
                        "Stoer-Wagner",
                        "Deterministic",
                        "O(VE + V² log V)",
                        "100% Guaranteed",
                    ],
                    ["Max-Flow", "Flow-Duality", "O(V² E²)", "100% (S-T Pairs)"],
                ],
                col_labels=[
                    Text("Name"),
                    Text("Type"),
                    Text("Time Complexity"),
                    Text("Success Rate"),
                ],
                include_outer_lines=True,
                line_config={"color": EDGE_COLOR},
            )
            .scale(0.6)
            .shift(DOWN * 0.2)
        )

        # Coloring rows
        table.add_highlighted_cell((2, 1), color="#161B22")
        table.add_highlighted_cell((3, 1), color="#161B22")
        table.add_highlighted_cell((4, 1), color="#161B22")
        table.add_highlighted_cell((5, 1), color="#161B22")

        self.play(Write(title))
        self.play(Create(table), run_time=6)  # 0.5x speed table draw
        self.wait(3)

        final = Text(
            "Approximation Algorithms: Trading absolute certainty for massive efficiency.",
            font_size=28,
            color=NODE_COLOR,
            weight=BOLD,
        ).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(final, shift=UP))
        self.wait(8)
        self.play(FadeOut(Group(*self.mobjects)))
