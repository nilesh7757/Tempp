from manim import *
import networkx as nx

class IntroScene(Scene):
    def construct(self):
        # 1. Title
        title = Text("Randomized Min-Cut", font_size=48).to_edge(UP)
        subtitle = Text("Karger's Algorithm", font_size=32, color=BLUE).next_to(title, DOWN)
        self.play(Write(title))
        self.play(FadeIn(subtitle))
        self.wait(1)
        
        # 2. Problem Definition
        # Create a small graph
        nodes = [1, 2, 3, 4, 5, 6]
        edges = [(1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 1), (1, 4), (2, 5)]
        
        g = Graph(nodes, edges, layout="spring", layout_scale=3)
        self.play(Create(g))
        self.wait(1)
        
        # Explain Min-Cut
        explanation = Text("Find a partition of nodes (S, V-S)\nthat minimizes the number of crossing edges.", font_size=24).to_edge(DOWN)
        self.play(Write(explanation))
        self.wait(2)
        
        # Show a sample cut (not min)
        # Cut between {1,2,3} and {4,5,6}
        # Edges crossing: (1,6), (1,4), (3,4), (2,5)? No, let's pick a simpler one.
        
        # Let's highlight edges for a cut
        cut_edges = [(1, 6), (1, 4), (3, 4)]
        self.play(g.animate.change_layout("shell"))
        self.wait(1)

        # Transition to next phase
        self.play(FadeOut(title), FadeOut(subtitle), FadeOut(explanation), FadeOut(g))

class ContractionConcept(Scene):
    def construct(self):
        title = Text("Core Operation: Edge Contraction", color=YELLOW).to_edge(UP)
        self.play(Write(title))
        
        # Visualizing a single contraction
        nodes = [1, 2, 3, 4]
        edges = [(1, 2), (2, 3), (3, 4), (4, 1), (1, 3)]
        g = Graph(nodes, edges, layout="circular", layout_scale=2)
        
        self.play(Create(g))
        self.wait(1)
        
        # Select edge (1, 2) to contract
        edge_to_contract = g.edges[(1, 2)]
        self.play(edge_to_contract.animate.set_color(RED).set_stroke(width=8))
        self.wait(1)
        
        # Contract nodes 1 and 2
        # In Manim, we'll manually animate the merge
        node1 = g.vertices[1]
        node2 = g.vertices[2]
        
        target_pos = (node1.get_center() + node2.get_center()) / 2
        
        # 1. Move nodes together
        # 2. Update edges
        self.play(
            node1.animate.move_to(target_pos),
            node2.animate.move_to(target_pos),
            run_time=1.5
        )
        
        # Replace with a "Super-Node"
        super_node = LabeledDot(Text("1,2"), radius=0.4).move_to(target_pos)
        self.play(FadeIn(super_node), FadeOut(node1), FadeOut(node2), FadeOut(edge_to_contract))
        
        # Note about self-loops
        self_loop_note = Text("Self-loops are removed", font_size=24, color=RED).to_edge(DOWN)
        self.play(Write(self_loop_note))
        self.wait(2)

class KargerExecution(Scene):
    def construct(self):
        title = Text("Karger's Algorithm: Step-by-Step", color=GREEN).to_edge(UP)
        self.play(Write(title))
        
        # Initial Graph (Small enough to follow)
        nodes = [0, 1, 2, 3, 4]
        edges = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (0, 2), (1, 3)]
        
        # We need to track the "mapping" of original nodes to super-nodes
        node_groups = {n: {n} for n in nodes}
        
        g = Graph(nodes, edges, layout="circular", layout_scale=2.5)
        self.play(Create(g))
        self.wait(1)
        
        # Run contractions to get to 2 nodes
        # For demo, we do it semi-manually to ensure smooth animation
        # Step 1: Contract 0 and 1
        self.contract_nodes(g, 0, 1, node_groups)
        self.wait(0.5)
        # Step 2: Contract 2 and 3
        self.contract_nodes(g, 2, 3, node_groups)
        self.wait(0.5)
        # Step 3: Contract 0 (which is 0+1) and 4
        self.contract_nodes(g, 0, 4, node_groups)
        self.wait(1)

        result = Text("Final 2 Super-nodes remain!", color=YELLOW).to_edge(DOWN)
        self.play(Write(result))
        self.wait(2)

    def contract_nodes(self, g, u, v, node_groups):
        node_u = g.vertices[u]
        node_v = g.vertices[v]
        mid_pos = (node_u.get_center() + node_v.get_center()) / 2
        
        node_groups[u].update(node_groups[v])
        
        # Animate merge
        self.play(
            node_u.animate.move_to(mid_pos),
            node_v.animate.move_to(mid_pos),
            run_time=1
        )
        # Cleanup v
        self.play(FadeOut(node_v))

class ProbabilityDerivation(Scene):
    def construct(self):
        title = Text("Why does it work? (The Math)", color=BLUE).to_edge(UP)
        self.play(Write(title))
        self.wait(1)

        # 1. Condition
        cond = Text("Algorithm succeeds if it NEVER contracts a min-cut edge.", font_size=28).next_to(title, DOWN)
        self.play(Write(cond))
        self.wait(2)

        # 2. First step prob
        step1 = MathTex(
            "P(E_1) = 1 - \\frac{\\text{size of min-cut}}{\\text{total edges}} = 1 - \\frac{k}{m}",
            font_size=36
        ).move_to(UP*0.5)
        self.play(Write(step1))
        self.wait(2)

        # 3. Use m >= nk/2
        bound = MathTex(
            "\\text{Since } m \\ge \\frac{nk}{2}, \\quad P(E_1) \\ge 1 - \\frac{2}{n} = \\frac{n-2}{n}",
            font_size=36
        ).next_to(step1, DOWN)
        self.play(Write(bound))
        self.wait(2)

        # 4. Telescoping Product
        self.play(FadeOut(cond), FadeOut(step1), FadeOut(bound))
        
        final_prod = MathTex(
            "P(\\text{success}) \\ge \\frac{n-2}{n} \\cdot \\frac{n-3}{n-1} \\cdot \\frac{n-4}{n-2} \\dots \\frac{2}{4} \\cdot \\frac{1}{3}",
            font_size=36
        )
        self.play(Write(final_prod))
        self.wait(3)

        # 5. Result
        result = MathTex(
            "P(\\text{success}) \\ge \\frac{2}{n(n-1)}",
            color=YELLOW,
            font_size=48
        ).next_to(final_prod, DOWN, buff=1)
        self.play(Write(result))
        self.wait(3)

class KargerSteinExplanation(Scene):
    def construct(self):
        title = Text("Karger-Stein Algorithm", color=ORANGE).to_edge(UP)
        self.play(Write(title))
        
        # 1. Motivation
        prob_note = Text("Basic Karger success chance is too low for large n.", font_size=28).next_to(title, DOWN)
        self.play(Write(prob_note))
        self.wait(2)
        
        # 2. Idea: Early vs Late
        idea = Text("Early contractions are SAFE.\nLate contractions are RISKY.", font_size=32).move_to(ORIGIN)
        self.play(FadeIn(idea))
        self.wait(2)
        
        self.play(FadeOut(prob_note), FadeOut(idea))
        
        # 3. Branching Visualization
        # We'll use a tree structure
        dot_root = Dot(UP*2)
        dot_l = Dot(LEFT*2 + DOWN*0.5)
        dot_r = Dot(RIGHT*2 + DOWN*0.5)
        
        line_l = Line(dot_root.get_center(), dot_l.get_center())
        line_r = Line(dot_root.get_center(), dot_r.get_center())
        
        self.play(Create(dot_root))
        label_root = Text("Contract to n/\u221A2", font_size=20).next_to(dot_root, UP)
        self.play(Write(label_root))
        
        self.play(Create(line_l), Create(line_r))
        self.play(Create(dot_l), Create(dot_r))
        
        label_l = Text("Branch 1", font_size=20).next_to(dot_l, LEFT)
        label_r = Text("Branch 2", font_size=20).next_to(dot_r, RIGHT)
        self.play(Write(label_l), Write(label_r))
        
        # Explain the efficiency
        efficiency = MathTex("T(n) = 2T(n/\\sqrt{2}) + O(n^2)", font_size=36).to_edge(DOWN)
        self.play(Write(efficiency))
        self.wait(2)
        
        final_prob = Text("Success probability: \u03a9(1/log n)", color=YELLOW, font_size=32).next_to(efficiency, UP)
        self.play(Write(final_prob))
        self.wait(3)

class ComparisonAndCases(Scene):
    def construct(self):
        title = Text("Performance Comparison", color=WHITE).to_edge(UP)
        self.play(Write(title))
        
        # 1. Bar Chart for Cycle C_8
        chart = BarChart(
            values=[0.037, 0.162],
            bar_names=["Karger", "Karger-Stein"],
            y_range=[0, 0.2, 0.05],
            y_length=4,
            x_length=6,
            axis_config={"font_size": 24}
        ).shift(DOWN*0.5)
        
        self.play(Create(chart))
        
        label = Text("Success Prob. on Cycle C_8", font_size=24).next_to(chart, UP)
        self.play(Write(label))
        self.wait(2)
        
        # 2. Key Takeaways
        self.play(FadeOut(chart), FadeOut(label))
        
        optimal = Text("Optimal Case: Dumbbell Graph", color=GREEN, font_size=32).shift(UP*1)
        worst = Text("Worst Case: Cycle Graph", color=RED, font_size=32).shift(DOWN*1)
        
        self.play(Write(optimal))
        self.wait(1)
        self.play(Write(worst))
        self.wait(2)
        
        # Conclusion
        conclusion = Text("Randomized algorithms can solve complex\ngraph problems with elegance and efficiency.", font_size=28, color=BLUE).to_edge(DOWN)
        self.play(FadeIn(conclusion))
        self.wait(3)
