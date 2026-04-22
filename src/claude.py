import networkx as nx
import numpy as np
from manim import *

# ─────────────────────────────────────────────
#  GLOBAL CONFIGURATION
# ─────────────────────────────────────────────
config.background_color = "#0A0E17"
config.pixel_height = 1080
config.pixel_width = 1920
config.frame_rate = 30

# ─────────────────────────────────────────────
#  PALETTE
# ─────────────────────────────────────────────
BG = "#0A0E17"
NODE_FILL = "#1A2332"
NODE_STROKE = "#4D9FEC"
EDGE_COL = "#2A3A4F"
GOLD = "#F2CC60"
CRIMSON = "#FF6B6B"
MINT = "#63F5C8"
LAVENDER = "#B39DDB"
WHITE_SOFT = "#E8EEF6"
DIM_TEXT = "#7A8A9A"
TEAL = "#26C6DA"
ORANGE_SOFT = "#FFA07A"


# ─────────────────────────────────────────────
#  HELPER: Styled node / edge configs
# ─────────────────────────────────────────────
def VX(r=0.30):
    return {
        "radius": r,
        "color": NODE_FILL,
        "stroke_color": NODE_STROKE,
        "stroke_width": 2.5,
        "fill_opacity": 1.0,
    }


def EX(w=3.0, c=EDGE_COL):
    return {"stroke_color": c, "stroke_width": w}


def glow_dot(pos, color=GOLD, r=0.32):
    outer = Circle(radius=r + 0.14, color=color, fill_opacity=0.18, stroke_width=0)
    inner = Circle(radius=r, color=color, fill_opacity=1.0, stroke_width=0)
    return VGroup(outer, inner).move_to(pos)


def section_title(text, sub=None):
    t = Text(text, font="Georgia", font_size=44, color=GOLD, weight=BOLD)
    group = VGroup(t)
    if sub:
        s = Text(sub, font="Georgia", font_size=24, color=DIM_TEXT, slant=ITALIC)
        group.add(s)
        group.arrange(DOWN, buff=0.3)
    return group.to_edge(UP, buff=0.55)


def info_bullet(lines, color=WHITE_SOFT, icon_color=GOLD, fs=26):
    vg = VGroup()
    for line in lines:
        icon = MathTex(r"\bullet", color=icon_color, font_size=fs + 4)
        txt = Text(line, font="Georgia", font_size=fs, color=color)
        row = VGroup(icon, txt).arrange(RIGHT, buff=0.35)
        vg.add(row)
    vg.arrange(DOWN, aligned_edge=LEFT, buff=0.42)
    return vg


def code_box(code_lines, title="Algorithm"):
    bg = RoundedRectangle(
        width=9,
        height=0.55 * len(code_lines) + 0.9,
        corner_radius=0.18,
        color=NODE_STROKE,
        fill_color="#111A28",
        fill_opacity=1.0,
        stroke_width=1.5,
    )
    ttl = Text(title, font="Courier New", font_size=20, color=GOLD).next_to(
        bg, UP, buff=0.15
    )
    lines_vg = (
        VGroup(
            *[
                Text(
                    l,
                    font="Courier New",
                    font_size=20,
                    color=MINT if l.strip().startswith("//") else WHITE_SOFT,
                )
                for l in code_lines
            ]
        )
        .arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        .move_to(bg)
    )
    return VGroup(bg, ttl, lines_vg)


# ─────────────────────────────────────────────
#  MAIN SCENE
# ─────────────────────────────────────────────
class MinCutV10(Scene):
    def construct(self):
        self.intro_title()  # 0. Intro
        self.foundations_text()  # 1a. Graph basics text
        self.foundations_graph()  # 1b. Labeled graph demo
        self.problem_statement()  # 2.  Min-Cut definition
        self.kargers_theory()  # 3a. Karger theory
        self.kargers_pseudocode()  # 3b. Pseudocode walkthrough
        self.kargers_full_dry_run()  # 3c. Step-by-step contraction
        self.kargers_probability()  # 3d. Probability analysis
        self.kargers_best_case()  # 3e. Best case
        self.kargers_worst_case()  # 3f. Worst case
        self.karger_stein_theory()  # 4a. Karger-Stein theory
        self.karger_stein_recursion_tree()  # 4b. Recursion tree
        self.karger_stein_dry_run()  # 4c. Dry run
        self.stoer_wagner_theory()  # 5a. Stoer-Wagner theory
        self.stoer_wagner_phase_dry_run()  # 5b. Phase animation
        self.max_flow_theory()  # 6a. Max-Flow theory
        self.max_flow_animation()  # 6b. Pipeline animation
        self.final_summary()  # 7.  Summary table

    # ══════════════════════════════════════════
    #  0. INTRO
    # ══════════════════════════════════════════
    def intro_title(self):
        course = Text(
            "IT584 · Approximation Algorithms",
            font="Georgia",
            font_size=28,
            color=DIM_TEXT,
        )
        title = Text(
            "Global Minimum Cut", font="Georgia", font_size=64, color=GOLD, weight=BOLD
        )
        sub = Text(
            "Algorithms, Analysis & Visualizations",
            font="Georgia",
            font_size=30,
            color=LAVENDER,
            slant=ITALIC,
        )
        names = VGroup(
            Text(
                "Nilesh Mori  202301473",
                font="Courier New",
                font_size=22,
                color=WHITE_SOFT,
            ),
            Text(
                "Harsh Maheriya  202301470",
                font="Courier New",
                font_size=22,
                color=WHITE_SOFT,
            ),
            Text(
                "Guide: Prof. Rachit Chaya",
                font="Courier New",
                font_size=22,
                color=MINT,
            ),
        ).arrange(DOWN, buff=0.28)

        stack = VGroup(course, title, sub).arrange(DOWN, buff=0.45).shift(UP * 1.0)
        names.next_to(stack, DOWN, buff=0.7)

        # Decorative horizontal rule
        rule = Line(LEFT * 5, RIGHT * 5, stroke_width=1.0, color=NODE_STROKE)
        rule.next_to(sub, DOWN, buff=0.18)

        self.play(FadeIn(course, shift=UP * 0.3), run_time=0.8)
        self.play(Write(title), run_time=1.8)
        self.play(FadeIn(sub, shift=UP * 0.2), FadeIn(rule), run_time=0.7)
        self.play(FadeIn(names, shift=UP * 0.2), run_time=0.9)
        self.wait(3.5)
        self.play(FadeOut(VGroup(stack, rule, names)), run_time=0.8)

    # ══════════════════════════════════════════
    #  1a. FOUNDATIONS — text
    # ══════════════════════════════════════════
    def foundations_text(self):
        title = section_title(
            "Chapter 1 · Graph Fundamentals", "Building the vocabulary we need"
        )
        bullets = info_bullet(
            [
                "A Graph  G = (V, E)  has Vertices V and Edges E.",
                "Each Edge  e ∈ E  connects two distinct vertices.",
                "Degree of a vertex = number of edges incident to it.",
                "A Multigraph allows multiple edges between the same pair.",
                "A weighted graph assigns a capacity  w(e) > 0  to each edge.",
            ]
        )
        bullets.next_to(title, DOWN, buff=0.75)

        self.play(Write(title), run_time=0.9)
        for i, b in enumerate(bullets):
            self.play(FadeIn(b, shift=RIGHT * 0.3), run_time=0.55)
            self.wait(2.2 if i < 2 else 1.8)
        self.wait(2.0)
        self.play(FadeOut(VGroup(title, bullets)), run_time=0.7)

    # ══════════════════════════════════════════
    #  1b. FOUNDATIONS — interactive graph
    # ══════════════════════════════════════════
    def foundations_graph(self):
        title = section_title("A Graph in Action")

        nodes = [1, 2, 3, 4, 5, 6]
        edges = [(1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 1), (1, 3), (2, 5), (4, 6)]
        g = Graph(
            nodes,
            edges,
            layout="circular",
            layout_scale=2.6,
            labels={n: Text(str(n), font_size=22, color=WHITE_SOFT) for n in nodes},
            vertex_config=VX(0.33),
            edge_config=EX(3.5),
        ).shift(DOWN * 0.3)

        self.play(Write(title), run_time=0.7)
        self.play(Create(g), run_time=1.8)
        self.wait(0.8)

        # Annotate a vertex
        arr_v = Arrow(
            g.vertices[1].get_center() + LEFT * 1.8 + UP * 0.8,
            g.vertices[1].get_center(),
            color=GOLD,
            buff=0.04,
            stroke_width=2.5,
        )
        lbl_v = Text("Vertex  (degree = 3)", font="Georgia", font_size=22, color=GOLD)
        lbl_v.next_to(arr_v.get_start(), LEFT, buff=0.1)

        self.play(Create(arr_v), Write(lbl_v), run_time=0.7)
        self.play(
            g.vertices[1].animate.set_fill(GOLD).set_stroke(color=GOLD), run_time=0.5
        )
        self.wait(2.0)

        # Annotate an edge
        arr_e = Arrow(
            g.edges[(1, 2)].get_center() + UP * 1.5,
            g.edges[(1, 2)].get_center(),
            color=MINT,
            buff=0.04,
            stroke_width=2.5,
        )
        lbl_e = Text("Edge (u, v)", font="Georgia", font_size=22, color=MINT)
        lbl_e.next_to(arr_e.get_start(), UP, buff=0.1)
        self.play(
            Create(arr_e),
            Write(lbl_e),
            g.edges[(1, 2)].animate.set_stroke(color=MINT, width=6),
            run_time=0.7,
        )
        self.wait(2.5)

        self.play(FadeOut(VGroup(title, g, arr_v, lbl_v, arr_e, lbl_e)), run_time=0.7)

    # ══════════════════════════════════════════
    #  2. PROBLEM STATEMENT
    # ══════════════════════════════════════════
    def problem_statement(self):
        title = section_title(
            "Chapter 2 · The Min-Cut Problem", "What exactly are we trying to solve?"
        )
        bullets = info_bullet(
            [
                "A Cut partitions V into two non-empty subsets  S  and  V\\S.",
                "The Cut-set contains every edge with one endpoint in S, one in V\\S.",
                "The Cut Value = total weight (or count) of cut-set edges.",
                "An S-T Min-Cut fixes source s ∈ S and sink t ∈ V\\S.",
                "A Global Min-Cut has NO fixed s or t — we minimise over all partitions.",
                "Applications: network reliability, image segmentation, VLSI design.",
            ],
            fs=25,
        )
        bullets.next_to(title, DOWN, buff=0.6)

        self.play(Write(title), run_time=0.9)
        for i, b in enumerate(bullets):
            self.play(FadeIn(b, shift=RIGHT * 0.3), run_time=0.55)
            self.wait(2.0 if i < 3 else 1.6)
        self.wait(1.5)

        # Quick visual of a cut
        self.play(FadeOut(VGroup(title, bullets)), run_time=0.7)

        # Visualise the partition with a dashed divider
        title2 = section_title("Visualising a Cut")
        self.play(Write(title2), run_time=0.7)

        nodes = [1, 2, 3, 4, 5, 6]
        pos = {
            1: [-3.5, 1.2, 0],
            2: [-3.5, -0.8, 0],
            3: [-1.8, 0.2, 0],
            4: [1.8, 0.2, 0],
            5: [3.5, 1.2, 0],
            6: [3.5, -0.8, 0],
        }
        cut_edges = [(3, 4)]
        safe_edges = [(1, 2), (1, 3), (2, 3), (4, 5), (4, 6), (5, 6)]
        all_edges = safe_edges + cut_edges

        g = Graph(
            nodes,
            all_edges,
            layout=pos,
            labels={n: Text(str(n), font_size=22, color=WHITE_SOFT) for n in nodes},
            vertex_config=VX(0.32),
            edge_config=EX(3.0),
        ).shift(DOWN * 0.3)

        self.play(Create(g), run_time=1.5)
        self.wait(0.7)

        # Colour the two sides
        for v in [1, 2, 3]:
            self.play(
                g.vertices[v].animate.set_fill(LAVENDER).set_stroke(color=LAVENDER),
                run_time=0.3,
            )
        for v in [4, 5, 6]:
            self.play(
                g.vertices[v].animate.set_fill(MINT).set_stroke(color=MINT),
                run_time=0.3,
            )

        # Highlight the cut edge
        self.play(
            g.edges[(3, 4)].animate.set_stroke(color=CRIMSON, width=8), run_time=0.5
        )
        self.wait(0.5)

        # Dashed cut line
        cut_line = DashedLine(
            UP * 2.5, DOWN * 2.5, color=CRIMSON, stroke_width=2.5, dash_length=0.18
        )
        cut_line.shift(DOWN * 0.3)
        lbl_cut = Text(
            "Cut-set: 1 edge   →   Cut Value = 1",
            font="Georgia",
            font_size=24,
            color=CRIMSON,
        ).to_edge(DOWN, buff=0.55)
        self.play(Create(cut_line), Write(lbl_cut), run_time=0.8)
        self.wait(3.5)
        self.play(FadeOut(VGroup(title2, g, cut_line, lbl_cut)), run_time=0.7)

    # ══════════════════════════════════════════
    #  3a. KARGER'S — theory
    # ══════════════════════════════════════════
    def kargers_theory(self):
        title = section_title(
            "Algorithm 1 · Karger's Randomized Contraction", "David R. Karger, 1993"
        )
        bullets = info_bullet(
            [
                "Core idea: randomly pick an edge (u, v) and merge u into v.",
                "Self-loops (u→u) are discarded; all other parallel edges are kept.",
                "Repeat until exactly 2 super-nodes remain.",
                "The edges between the 2 super-nodes form one candidate cut.",
                "Run many times  (O(n² log n)  trials) and return the minimum seen.",
                "Time per trial: O(n²).   Total with repetitions: O(n⁴ log n).",
            ],
            fs=25,
        )
        bullets.next_to(title, DOWN, buff=0.65)
        self.play(Write(title), run_time=0.9)
        for i, b in enumerate(bullets):
            self.play(FadeIn(b, shift=RIGHT * 0.3), run_time=0.55)
            self.wait(2.2 if i < 3 else 1.8)
        self.wait(1.5)
        self.play(FadeOut(VGroup(title, bullets)), run_time=0.7)

    # ══════════════════════════════════════════
    #  3b. KARGER'S — pseudocode
    # ══════════════════════════════════════════
    def kargers_pseudocode(self):
        title = section_title("Karger · Pseudocode")
        self.play(Write(title), run_time=0.7)

        code_lines = [
            "function Karger(G):                         ",
            "    while |V(G)| > 2:                       ",
            "        // Pick a uniformly random edge e   ",
            "        e = random_edge(G)                  ",
            "        // Contract endpoints of e          ",
            "        G = contract(G, e)                  ",
            "        // Remove self-loops                ",
            "        G = remove_self_loops(G)            ",
            "    return edges_between(super_nodes(G))    ",
        ]
        box = code_box(code_lines, title="Karger's Contraction  –  O(n²) per trial")
        box.next_to(title, DOWN, buff=0.55).scale(0.92)
        self.play(FadeIn(box), run_time=1.0)

        # Step-by-step highlight each key line
        highlights = [1, 3, 5, 7, 8]
        bg_rect = BackgroundRectangle(
            box[2][1], color=GOLD, buff=0.06, fill_opacity=0.22
        )
        self.add(bg_rect)
        explanations = [
            "Loop while more than 2 super-nodes remain.",
            "Choose any edge uniformly at random.",
            "Merge the two endpoints into one super-node.",
            "Self-loops created during merge are deleted.",
            "Remaining edges = our candidate min-cut.",
        ]
        exp_text = Text("", font="Georgia", font_size=22, color=GOLD).to_edge(
            DOWN, buff=0.55
        )
        self.add(exp_text)

        for idx, (line_idx, exp) in enumerate(zip(highlights, explanations)):
            target_line = box[2][line_idx]
            new_bg = BackgroundRectangle(
                target_line, color=GOLD, buff=0.06, fill_opacity=0.22
            )
            new_exp = Text(exp, font="Georgia", font_size=23, color=GOLD).to_edge(
                DOWN, buff=0.55
            )
            self.play(
                Transform(bg_rect, new_bg), Transform(exp_text, new_exp), run_time=0.5
            )
            self.wait(2.2)

        self.wait(1.0)
        self.play(FadeOut(VGroup(title, box, bg_rect, exp_text)), run_time=0.7)

    # ══════════════════════════════════════════
    #  3c. KARGER'S — full dry run (6 nodes)
    # ══════════════════════════════════════════
    def kargers_full_dry_run(self):
        title = section_title(
            "Karger · Full Step-by-Step Dry Run",
            "Tracing every contraction on a 6-node graph",
        )
        self.play(Write(title), run_time=0.8)

        # ── initial graph ──
        #   1 ── 2 ── 3
        #   |  ╲ |    |
        #   6    5 ── 4
        nodes = [1, 2, 3, 4, 5, 6]
        edges = [(1, 2), (2, 3), (3, 4), (4, 5), (5, 2), (5, 6), (6, 1), (1, 5)]
        pos = {
            1: [-2.8, 1.4, 0],
            2: [0.0, 1.4, 0],
            3: [2.8, 1.4, 0],
            4: [2.8, -1.4, 0],
            5: [0.0, -1.4, 0],
            6: [-2.8, -1.4, 0],
        }

        g = Graph(
            nodes,
            edges,
            layout=pos,
            labels={n: Text(str(n), font_size=22, color=WHITE_SOFT) for n in nodes},
            vertex_config=VX(0.33),
            edge_config=EX(3.0),
        ).shift(DOWN * 0.2)

        step_lbl = Text(
            "Initial Graph  |V| = 6  |E| = 8", font="Georgia", font_size=24, color=MINT
        ).to_edge(DOWN, buff=0.55)
        self.play(Create(g), FadeIn(step_lbl), run_time=1.5)
        self.wait(1.5)

        def update_step(msg):
            new_lbl = Text(msg, font="Georgia", font_size=24, color=MINT).to_edge(
                DOWN, buff=0.55
            )
            self.play(Transform(step_lbl, new_lbl), run_time=0.45)

        # ── Step 1: contract edge (6,1) → merge 6 into 1 ──
        update_step("Step 1 · Randomly selected edge  (6, 1)")
        self.play(g.edges[(6, 1)].animate.set_stroke(color=GOLD, width=9), run_time=0.5)
        self.wait(1.2)
        update_step("Step 1 · Contract: merge node 6 into node 1")
        self.play(
            g.vertices[6].animate.move_to(g.vertices[1].get_center()), run_time=0.9
        )
        self.play(
            g.edges[(5, 6)].animate.set_stroke(color=LAVENDER, width=6), run_time=0.4
        )
        # Show parallel edge label
        par_lbl = Text(
            "parallel edge kept", font="Georgia", font_size=19, color=LAVENDER
        )
        par_lbl.next_to(g.edges[(5, 6)], LEFT, buff=0.15)
        self.play(FadeIn(par_lbl), run_time=0.4)
        self.wait(1.8)
        self.play(FadeOut(par_lbl), run_time=0.3)

        # ── Step 2: contract edge (2,5) ──
        update_step("Step 2 · Randomly selected edge  (2, 5)")
        self.play(g.edges[(5, 2)].animate.set_stroke(color=GOLD, width=9), run_time=0.5)
        self.wait(1.0)
        update_step("Step 2 · Contract: merge node 5 into node 2")
        self.play(
            g.vertices[5].animate.move_to(g.vertices[2].get_center()), run_time=0.9
        )
        self.wait(1.5)

        # ── Step 3: contract edge (3,4) ──
        update_step("Step 3 · Randomly selected edge  (3, 4)")
        self.play(g.edges[(3, 4)].animate.set_stroke(color=GOLD, width=9), run_time=0.5)
        self.wait(1.0)
        update_step("Step 3 · Contract: merge node 4 into node 3")
        self.play(
            g.vertices[4].animate.move_to(g.vertices[3].get_center()), run_time=0.9
        )
        self.wait(1.5)

        # ── Step 4: contract edge (1,2) ──
        update_step("Step 4 · Randomly selected edge  (1, 2)")
        self.play(g.edges[(1, 2)].animate.set_stroke(color=GOLD, width=9), run_time=0.5)
        self.wait(1.0)
        update_step("Step 4 · Contract: merge node 2 into node 1")
        self.play(
            g.vertices[2].animate.move_to(g.vertices[1].get_center()), run_time=0.9
        )
        self.wait(1.5)

        # ── Only 2 super-nodes remain: {1,2,5,6} vs {3,4} ──
        update_step("⬡  2 super-nodes remain  →  candidate cut edges shown in red")
        remaining_cut = g.edges[(2, 3)]
        self.play(
            remaining_cut.animate.set_stroke(color=CRIMSON, width=10), run_time=0.6
        )
        self.wait(0.5)
        result = Text(
            "Candidate Min-Cut = 2 edges  (edges between super-nodes)",
            font="Georgia",
            font_size=24,
            color=CRIMSON,
        ).to_edge(DOWN, buff=0.55)
        self.play(Transform(step_lbl, result), run_time=0.5)
        self.wait(3.5)
        self.play(FadeOut(VGroup(title, g, step_lbl)), run_time=0.7)

    # ══════════════════════════════════════════
    #  3d. KARGER'S — probability analysis
    # ══════════════════════════════════════════
    def kargers_probability(self):
        title = section_title(
            "Karger · Success Probability", "Why does it work? Let's count the odds."
        )
        self.play(Write(title), run_time=0.8)

        lines = [
            ("Let  k  = min-cut value  (number of cut edges).", WHITE_SOFT),
            ("Every vertex has degree ≥ k,  so  |E| ≥ nk/2.", WHITE_SOFT),
            ("P(safe step 1) = 1 – k / |E|  ≥  1 – 2/n.", MINT),
            ("P(safe step 2) = P(safe step 1) · (1 – 2/(n-1)).", MINT),
            ("P(success in one trial)  ≥  ∏  (1 – 2/j)  =  2 / (n(n-1)).", GOLD),
            ("After  n² ln n  trials, P(always failing)  →  1/n.", GOLD),
            (
                "Key insight: rare min-cut edges survive with good probability!",
                LAVENDER,
            ),
        ]
        vg = VGroup()
        for text, col in lines:
            t = Text(text, font="Georgia", font_size=24, color=col)
            vg.add(t)
        vg.arrange(DOWN, aligned_edge=LEFT, buff=0.38)
        vg.next_to(title, DOWN, buff=0.65)

        for i, item in enumerate(vg):
            self.play(FadeIn(item, shift=RIGHT * 0.25), run_time=0.5)
            self.wait(2.5 if i >= 2 else 1.8)
        self.wait(2.0)
        self.play(FadeOut(VGroup(title, vg)), run_time=0.7)

    # ══════════════════════════════════════════
    #  3e. BEST CASE — Dumbbell
    # ══════════════════════════════════════════
    def kargers_best_case(self):
        title = section_title(
            "Karger · Best Case: The Dumbbell Graph",
            "Two dense cliques connected by a single bridge",
        )
        self.play(Write(title), run_time=0.8)

        # Left clique: nodes 1-5  Right clique: 6-10  Bridge: (5,6)
        nodes = list(range(1, 11))
        # Dense cliques
        left_clique = [(i, j) for i in range(1, 5) for j in range(i + 1, 6)]
        right_clique = [(i, j) for i in range(6, 10) for j in range(i + 1, 11)]
        bridge = [(5, 6)]
        all_edges = left_clique + right_clique + bridge

        r = 1.55
        pos = {}
        for i, n in enumerate(range(1, 6)):
            angle = i * TAU / 5
            pos[n] = [r * np.cos(angle) - 3.2, r * np.sin(angle), 0]
        for i, n in enumerate(range(6, 11)):
            angle = i * TAU / 5
            pos[n] = [r * np.cos(angle) + 3.2, r * np.sin(angle), 0]

        g = Graph(
            nodes,
            all_edges,
            layout=pos,
            labels={n: Text(str(n), font_size=20, color=WHITE_SOFT) for n in nodes},
            vertex_config=VX(0.28),
            edge_config=EX(2.5),
        ).shift(DOWN * 0.25)

        self.play(Create(g), run_time=2.0)
        self.wait(1.0)

        # Highlight cliques
        for n in range(1, 6):
            self.play(
                g.vertices[n].animate.set_fill(LAVENDER).set_stroke(LAVENDER),
                run_time=0.12,
            )
        for n in range(6, 11):
            self.play(
                g.vertices[n].animate.set_fill(MINT).set_stroke(MINT), run_time=0.12
            )
        self.wait(0.5)

        # Highlight bridge
        self.play(
            g.edges[(5, 6)].animate.set_stroke(color=CRIMSON, width=10), run_time=0.6
        )
        bridge_lbl = Text(
            "Min-Cut bridge  (k = 1)", font="Georgia", font_size=23, color=CRIMSON
        ).to_edge(DOWN, buff=1.1)
        self.play(Write(bridge_lbl), run_time=0.5)
        self.wait(1.0)

        # Probability annotation
        left_info = Text("Left clique: 10 internal edges", font_size=21, color=LAVENDER)
        right_info = Text("Right clique: 10 internal edges", font_size=21, color=MINT)
        prob_info = Text(
            "P(picking bridge in first step)  =  1 / 21  ≈ 4.8%",
            font_size=23,
            color=GOLD,
        )
        anno = VGroup(left_info, right_info, prob_info).arrange(DOWN, buff=0.3)
        anno.to_edge(DOWN, buff=0.2)
        self.play(Transform(bridge_lbl, anno), run_time=0.6)
        self.wait(3.5)

        note = Text(
            "Very dense cliques massively protect the min-cut edge!",
            font="Georgia",
            font_size=26,
            color=GOLD,
            weight=BOLD,
        ).to_edge(DOWN, buff=0.2)
        self.play(Transform(bridge_lbl, note), run_time=0.5)
        self.wait(3.5)
        self.play(FadeOut(VGroup(title, g, bridge_lbl)), run_time=0.7)

    # ══════════════════════════════════════════
    #  3f. WORST CASE — Cycle
    # ══════════════════════════════════════════
    def kargers_worst_case(self):
        title = section_title(
            "Karger · Worst Case: The Cycle Graph",
            "Every edge is equally likely — and any is a min-cut edge",
        )
        self.play(Write(title), run_time=0.8)

        n = 8
        nodes = list(range(n))
        edges = list(nx.cycle_graph(n).edges())
        g = Graph(
            nodes,
            edges,
            layout="circular",
            layout_scale=2.4,
            labels={i: Text(str(i), font_size=22, color=WHITE_SOFT) for i in nodes},
            vertex_config=VX(0.30),
            edge_config=EX(3.5),
        ).shift(DOWN * 0.3)

        self.play(Create(g), run_time=1.8)
        self.wait(1.0)

        # All edges could be min-cut edges — flash them all red
        for e in edges:
            self.play(
                g.edges[e].animate.set_stroke(color=CRIMSON, width=6), run_time=0.18
            )
        self.wait(0.5)

        info = (
            VGroup(
                Text(
                    "Min-cut value k = 2  (any two adjacent edges).",
                    font_size=22,
                    color=WHITE_SOFT,
                ),
                Text(
                    "P(safe first step) = 1 – 2/n = 1 – 2/8 = 75%.",
                    font_size=22,
                    color=MINT,
                ),
                Text(
                    "BUT: as contractions proceed probability degrades sharply.",
                    font_size=22,
                    color=CRIMSON,
                ),
                Text(
                    "→  Many repetitions REQUIRED to achieve good confidence.",
                    font_size=22,
                    color=GOLD,
                ),
            )
            .arrange(DOWN, aligned_edge=LEFT, buff=0.35)
            .to_edge(DOWN, buff=0.25)
        )

        for item in info:
            self.play(FadeIn(item, shift=RIGHT * 0.2), run_time=0.45)
            self.wait(2.2)
        self.wait(2.0)
        self.play(FadeOut(VGroup(title, g, info)), run_time=0.7)

    # ══════════════════════════════════════════
    #  4a. KARGER-STEIN — theory
    # ══════════════════════════════════════════
    def karger_stein_theory(self):
        title = section_title(
            "Algorithm 2 · Karger-Stein",
            "Karger & Stein, 1996  —  Recursive divide & repeat",
        )
        bullets = info_bullet(
            [
                "Key insight: failure probability skyrockets when |V| is small.",
                "Solution: contract from n nodes down to only  ⌈n/√2⌉  nodes.",
                "Then FORK into TWO independent sub-problems (recursive calls).",
                "Each sub-problem contracts further and forks again.",
                "Return the minimum cut across all leaf solutions.",
                "Success probability per trial ≥  Ω(1 / log n).",
                "Total time:  O(n² log³ n)  — much faster than naïve repetition.",
            ],
            fs=25,
        )
        bullets.next_to(title, DOWN, buff=0.6)
        self.play(Write(title), run_time=0.9)
        for i, b in enumerate(bullets):
            self.play(FadeIn(b, shift=RIGHT * 0.3), run_time=0.5)
            self.wait(2.0 if i < 4 else 1.6)
        self.wait(1.5)
        self.play(FadeOut(VGroup(title, bullets)), run_time=0.7)

    # ══════════════════════════════════════════
    #  4b. KARGER-STEIN — recursion tree
    # ══════════════════════════════════════════
    def karger_stein_recursion_tree(self):
        title = section_title("Karger-Stein · Recursion Tree")
        self.play(Write(title), run_time=0.7)

        def make_node(pos, label, color=NODE_STROKE):
            c = Circle(
                radius=0.38,
                fill_color=NODE_FILL,
                fill_opacity=1,
                stroke_color=color,
                stroke_width=2.5,
            ).move_to(pos)
            t = Text(label, font_size=19, color=WHITE_SOFT).move_to(pos)
            return VGroup(c, t)

        # Tree layout
        root = make_node(UP * 2.5, "n nodes", GOLD)
        l1 = make_node(LEFT * 3.5 + UP * 0.5, "n/√2", MINT)
        r1 = make_node(RIGHT * 3.5 + UP * 0.5, "n/√2", MINT)
        l2a = make_node(LEFT * 5.5 + DOWN * 1.5, "n/2", LAVENDER)
        l2b = make_node(LEFT * 1.5 + DOWN * 1.5, "n/2", LAVENDER)
        r2a = make_node(RIGHT * 1.5 + DOWN * 1.5, "n/2", LAVENDER)
        r2b = make_node(RIGHT * 5.5 + DOWN * 1.5, "n/2", LAVENDER)
        leaves = [
            make_node(pos, "2 nodes", CRIMSON)
            for pos in [
                LEFT * 6 + DOWN * 3.2,
                LEFT * 5 + DOWN * 3.2,
                LEFT * 2 + DOWN * 3.2,
                LEFT * 1 + DOWN * 3.2,
                RIGHT * 1 + DOWN * 3.2,
                RIGHT * 2 + DOWN * 3.2,
                RIGHT * 5 + DOWN * 3.2,
                RIGHT * 6 + DOWN * 3.2,
            ]
        ]

        arcs = [
            Line(root[0].get_bottom(), l1[0].get_top(), stroke_width=2, color=EDGE_COL),
            Line(root[0].get_bottom(), r1[0].get_top(), stroke_width=2, color=EDGE_COL),
            Line(l1[0].get_bottom(), l2a[0].get_top(), stroke_width=2, color=EDGE_COL),
            Line(l1[0].get_bottom(), l2b[0].get_top(), stroke_width=2, color=EDGE_COL),
            Line(r1[0].get_bottom(), r2a[0].get_top(), stroke_width=2, color=EDGE_COL),
            Line(r1[0].get_bottom(), r2b[0].get_top(), stroke_width=2, color=EDGE_COL),
        ]

        level_labels = [
            Text("Level 0: contract to n/√2, then fork ×2", font_size=20, color=GOLD)
            .to_edge(RIGHT)
            .shift(UP * 0.5),
            Text("Level 1: contract to n/2, fork ×2 again", font_size=20, color=MINT)
            .to_edge(RIGHT)
            .shift(DOWN * 0.5),
            Text("Leaves: 2 super-nodes → read off cut", font_size=20, color=LAVENDER)
            .to_edge(RIGHT)
            .shift(DOWN * 1.5),
        ]

        all_nodes = [root, l1, r1, l2a, l2b, r2a, r2b] + leaves
        tree = VGroup(*all_nodes, *arcs).scale(0.82).shift(LEFT * 0.5 + DOWN * 0.1)

        self.play(*[FadeIn(n, run_time=0.4) for n in [root, l1, r1]])
        self.play(*[Create(a, run_time=0.4) for a in arcs[:2]])
        self.play(FadeIn(level_labels[0]), run_time=0.5)
        self.wait(1.8)

        self.play(*[FadeIn(n, run_time=0.35) for n in [l2a, l2b, r2a, r2b]])
        self.play(*[Create(a, run_time=0.35) for a in arcs[2:]])
        self.play(FadeIn(level_labels[1]), run_time=0.5)
        self.wait(1.8)

        self.play(*[FadeIn(n, run_time=0.2) for n in leaves])
        self.play(FadeIn(level_labels[2]), run_time=0.5)
        self.wait(2.5)

        best = Text(
            "✓  Return the minimum over all leaf cuts.",
            font="Georgia",
            font_size=25,
            color=GOLD,
        ).to_edge(DOWN, buff=0.4)
        self.play(Write(best), run_time=0.6)
        self.wait(3.0)
        self.play(FadeOut(VGroup(title, tree, *level_labels, best)), run_time=0.7)

    # ══════════════════════════════════════════
    #  4c. KARGER-STEIN — short dry run
    # ══════════════════════════════════════════
    def karger_stein_dry_run(self):
        title = section_title(
            "Karger-Stein · Dry Run on 8-Node Graph", "Contracting to 6, then forking"
        )
        self.play(Write(title), run_time=0.8)

        nodes = list(range(1, 9))
        edges = [
            (1, 2),
            (2, 3),
            (3, 4),
            (4, 1),
            (1, 3),
            (5, 6),
            (6, 7),
            (7, 8),
            (8, 5),
            (5, 7),
            (4, 5),
            (3, 6),
        ]
        pos = {
            1: [-3.2, 1.5, 0],
            2: [-1.0, 2.5, 0],
            3: [-1.0, 0.5, 0],
            4: [-3.2, -0.5, 0],
            5: [1.0, 0.5, 0],
            6: [3.2, 1.5, 0],
            7: [3.2, -0.5, 0],
            8: [1.0, -1.5, 0],
        }
        g = Graph(
            nodes,
            edges,
            layout=pos,
            labels={n: Text(str(n), font_size=20, color=WHITE_SOFT) for n in nodes},
            vertex_config=VX(0.28),
            edge_config=EX(2.8),
        ).shift(DOWN * 0.25)

        step = Text(
            "Initial graph  |V| = 8", font="Georgia", font_size=23, color=MINT
        ).to_edge(DOWN, buff=0.55)
        self.play(Create(g), FadeIn(step), run_time=1.8)
        self.wait(1.2)

        # Phase 1: contract until |V| = ⌈8/√2⌉ = 6
        contracts = [(1, 2), (5, 6)]
        for u, v in contracts:
            new_step = Text(
                f"Contract edge  ({u},{v})  →  merge into super-node",
                font="Georgia",
                font_size=23,
                color=GOLD,
            ).to_edge(DOWN, buff=0.55)
            self.play(
                g.edges[(u, v)].animate.set_stroke(color=GOLD, width=9), run_time=0.45
            )
            self.play(Transform(step, new_step), run_time=0.35)
            self.play(
                g.vertices[v].animate.move_to(g.vertices[u].get_center()), run_time=0.7
            )
            self.wait(1.2)

        fork_text = Text(
            "|V| = 6 = ⌈8/√2⌉  →  FORK into 2 independent recursions",
            font="Georgia",
            font_size=23,
            color=CRIMSON,
        ).to_edge(DOWN, buff=0.55)
        self.play(Transform(step, fork_text), run_time=0.5)

        # Fork arrow visual
        arr_l = Arrow(ORIGIN, LEFT * 2.5 + DOWN * 1.2, color=MINT, stroke_width=3)
        arr_r = Arrow(ORIGIN, RIGHT * 2.5 + DOWN * 1.2, color=LAVENDER, stroke_width=3)
        fork_grp = VGroup(arr_l, arr_r).shift(UP * 0.2)
        self.play(Create(fork_grp), run_time=0.7)
        self.wait(2.5)
        self.play(FadeOut(VGroup(title, g, step, fork_grp)), run_time=0.7)

    # ══════════════════════════════════════════
    #  5a. STOER-WAGNER — theory
    # ══════════════════════════════════════════
    def stoer_wagner_theory(self):
        title = section_title(
            "Algorithm 3 · Stoer-Wagner",
            "Stoer & Wagner, 1997  —  Deterministic, O(VE + V² log V)",
        )
        bullets = info_bullet(
            [
                "Does NOT use randomness or flows — purely deterministic.",
                "Repeatedly performs a 'Minimum Cut Phase'.",
                "Each phase uses Maximum Adjacency Ordering (MAO) of vertices.",
                "MAO: always add the vertex most tightly connected to the grown set.",
                "The last two vertices added in a phase give a 's-t min-cut' candidate.",
                "Merge those two vertices and repeat for V-1 phases.",
                "Track the minimum cut seen across all phases — that is the answer.",
            ],
            fs=25,
        )
        bullets.next_to(title, DOWN, buff=0.6)
        self.play(Write(title), run_time=0.9)
        for i, b in enumerate(bullets):
            self.play(FadeIn(b, shift=RIGHT * 0.3), run_time=0.5)
            self.wait(2.0 if i < 4 else 1.7)
        self.wait(1.5)
        self.play(FadeOut(VGroup(title, bullets)), run_time=0.7)

    # ══════════════════════════════════════════
    #  5b. STOER-WAGNER — phase dry run
    # ══════════════════════════════════════════
    def stoer_wagner_phase_dry_run(self):
        title = section_title(
            "Stoer-Wagner · Phase 1 Dry Run", "Maximum Adjacency Ordering in action"
        )
        self.play(Write(title), run_time=0.8)

        nodes = [1, 2, 3, 4, 5]
        edges_weighted = {
            (1, 2): 4,
            (1, 3): 3,
            (2, 3): 2,
            (2, 4): 3,
            (3, 4): 5,
            (3, 5): 1,
            (4, 5): 6,
        }
        edges = list(edges_weighted.keys())
        pos = {
            1: [-3.5, 0, 0],
            2: [-1.2, 1.8, 0],
            3: [0.0, -1.0, 0],
            4: [1.8, 1.8, 0],
            5: [3.5, 0, 0],
        }
        g = Graph(
            nodes,
            edges,
            layout=pos,
            labels={n: Text(str(n), font_size=22, color=WHITE_SOFT) for n in nodes},
            vertex_config=VX(0.33),
            edge_config=EX(3.0),
        ).shift(DOWN * 0.2)

        # Weight labels
        weight_lbls = VGroup()
        for (u, v), w in edges_weighted.items():
            mid = (g.vertices[u].get_center() + g.vertices[v].get_center()) / 2
            wl = Text(
                str(w), font="Courier New", font_size=18, color=ORANGE_SOFT
            ).move_to(mid + UP * 0.2)
            weight_lbls.add(wl)

        self.play(Create(g), FadeIn(weight_lbls), run_time=1.8)
        self.wait(1.0)

        step = Text("", font="Georgia", font_size=22, color=MINT).to_edge(
            DOWN, buff=0.55
        )
        self.add(step)

        mao_order = []
        key_values = {n: 0 for n in nodes}

        def update_step(msg, color=MINT):
            new_s = Text(msg, font="Georgia", font_size=22, color=color).to_edge(
                DOWN, buff=0.55
            )
            self.play(Transform(step, new_s), run_time=0.35)

        # MAO steps
        # --- Start with node 1 ---
        update_step("MAO start: arbitrarily pick node 1 (key = 0)")
        self.play(g.vertices[1].animate.set_fill(GOLD).set_stroke(GOLD), run_time=0.4)
        mao_order.append(1)
        self.wait(1.2)

        # Update keys: neighbors of 1 → 2 gets +4, 3 gets +3
        key_values[2] += 4
        key_values[3] += 3
        update_step("Update keys: node 2 → key=4,  node 3 → key=3")
        self.wait(1.5)

        # Pick node 2 (max key = 4)
        update_step("Pick node with max key: node 2  (key = 4)")
        self.play(
            g.vertices[2].animate.set_fill(GOLD).set_stroke(GOLD),
            g.edges[(1, 2)].animate.set_stroke(color=GOLD, width=8),
            run_time=0.5,
        )
        mao_order.append(2)
        self.wait(1.2)

        key_values[3] += 2
        key_values[4] += 3
        update_step("Update keys: node 3 → key=5,  node 4 → key=3")
        self.wait(1.5)

        # Pick node 3 (max key = 5)
        update_step("Pick node with max key: node 3  (key = 5)")
        self.play(
            g.vertices[3].animate.set_fill(GOLD).set_stroke(GOLD),
            g.edges[(1, 3)].animate.set_stroke(color=GOLD, width=8),
            g.edges[(2, 3)].animate.set_stroke(color=GOLD, width=8),
            run_time=0.5,
        )
        mao_order.append(3)
        self.wait(1.2)

        key_values[4] += 5
        key_values[5] += 1
        update_step("Update keys: node 4 → key=8,  node 5 → key=1")
        self.wait(1.5)

        # Pick node 4 (max key = 8)
        update_step("Pick node with max key: node 4  (key = 8)")
        self.play(
            g.vertices[4].animate.set_fill(GOLD).set_stroke(GOLD),
            g.edges[(2, 4)].animate.set_stroke(color=GOLD, width=8),
            g.edges[(3, 4)].animate.set_stroke(color=GOLD, width=8),
            run_time=0.5,
        )
        mao_order.append(4)
        self.wait(1.2)

        key_values[5] += 6
        update_step("Last node: node 5  (key = 7)")
        self.play(
            g.vertices[5].animate.set_fill(CRIMSON).set_stroke(CRIMSON), run_time=0.4
        )
        mao_order.append(5)
        self.wait(1.0)

        # Phase result
        update_step(f"Phase 1 cut: key(5) = 7  →  candidate min-cut value = 7", CRIMSON)
        self.wait(1.0)

        merge_msg = Text(
            "Now merge nodes 4 and 5, continue to Phase 2...",
            font="Georgia",
            font_size=22,
            color=LAVENDER,
        ).to_edge(DOWN, buff=0.55)
        self.play(Transform(step, merge_msg), run_time=0.4)
        self.play(
            g.vertices[5].animate.move_to(g.vertices[4].get_center()), run_time=0.8
        )
        self.wait(2.5)

        self.play(FadeOut(VGroup(title, g, weight_lbls, step)), run_time=0.7)

    # ══════════════════════════════════════════
    #  6a. MAX-FLOW — theory
    # ══════════════════════════════════════════
    def max_flow_theory(self):
        title = section_title(
            "Algorithm 4 · Max-Flow Min-Cut Theorem", "Ford & Fulkerson, 1956"
        )
        bullets = info_bullet(
            [
                "Max-Flow Min-Cut Theorem: max flow = min cut  (for any s, t).",
                "To find a global min-cut: fix s, iterate t over all V\\{s}.",
                "Run max-flow for each pair (s, t)  →  return the minimum.",
                "After max-flow, the min-cut is the residual s-reachable set.",
                "Time: O(V × max_flow_time)   best via Orlin: O(V × VE) = O(V²E).",
                "Advantage: handles weighted edges naturally.",
                "Disadvantage: requires fixed source — not purely 'global'.",
            ],
            fs=25,
        )
        bullets.next_to(title, DOWN, buff=0.6)
        self.play(Write(title), run_time=0.9)
        for i, b in enumerate(bullets):
            self.play(FadeIn(b, shift=RIGHT * 0.3), run_time=0.5)
            self.wait(2.0 if i < 4 else 1.7)
        self.wait(1.5)
        self.play(FadeOut(VGroup(title, bullets)), run_time=0.7)

    # ══════════════════════════════════════════
    #  6b. MAX-FLOW — pipeline animation
    # ══════════════════════════════════════════
    def max_flow_animation(self):
        title = section_title("Max-Flow · Augmenting Paths Visualization")
        self.play(Write(title), run_time=0.7)

        # Network: S → A → B → T  with bypass S → C → T
        nodes_pos = {
            "S": [-5.0, 0, 0],
            "A": [-2.0, 1.5, 0],
            "B": [1.5, 1.5, 0],
            "C": [-0.5, -1.2, 0],
            "T": [4.5, 0, 0],
        }
        capacities = {
            ("S", "A"): 10,
            ("A", "B"): 8,
            ("B", "T"): 6,
            ("S", "C"): 5,
            ("C", "T"): 5,
        }
        nodes = list(nodes_pos.keys())
        edges = list(capacities.keys())

        # Build manually with circles + arrows + labels
        vcircles = {}
        for n, p in nodes_pos.items():
            col = GOLD if n in ("S", "T") else NODE_FILL
            sc = GOLD if n in ("S", "T") else NODE_STROKE
            c = Circle(
                radius=0.45,
                fill_color=col,
                fill_opacity=1,
                stroke_color=sc,
                stroke_width=2.5,
            ).move_to(p)
            lbl = Text(n, font_size=24, color=WHITE_SOFT).move_to(p)
            vcircles[n] = VGroup(c, lbl)

        arrows = {}
        cap_labels = VGroup()
        for (u, v), cap in capacities.items():
            start = np.array(nodes_pos[u]) + [0.45, 0, 0]
            end = np.array(nodes_pos[v]) + [-0.45, 0, 0]
            # adjust for angled edges
            direction = np.array(nodes_pos[v]) - np.array(nodes_pos[u])
            direction /= np.linalg.norm(direction)
            start = np.array(nodes_pos[u]) + direction * 0.48
            end = np.array(nodes_pos[v]) - direction * 0.48
            a = Arrow(
                start, end, buff=0, stroke_width=4, color=EDGE_COL, tip_length=0.22
            )
            arrows[(u, v)] = a
            mid = (np.array(nodes_pos[u]) + np.array(nodes_pos[v])) / 2
            cl = Text(
                f"cap={cap}", font="Courier New", font_size=18, color=ORANGE_SOFT
            ).move_to(mid + UP * 0.28)
            cap_labels.add(cl)

        all_vg = VGroup(*vcircles.values(), *arrows.values(), cap_labels)
        self.play(*[FadeIn(v) for v in vcircles.values()], run_time=0.7)
        self.play(
            *[Create(a) for a in arrows.values()], FadeIn(cap_labels), run_time=1.0
        )
        self.wait(1.0)

        step = Text("", font="Georgia", font_size=22, color=MINT).to_edge(
            DOWN, buff=0.55
        )
        self.add(step)

        def upd(msg, col=MINT):
            ns = Text(msg, font="Georgia", font_size=22, color=col).to_edge(
                DOWN, buff=0.55
            )
            self.play(Transform(step, ns), run_time=0.4)

        # Augmenting path 1: S → A → B → T, flow = 6
        upd("Augmenting Path 1: S → A → B → T   (bottleneck = min(10,8,6) = 6)", MINT)
        for u, v in [("S", "A"), ("A", "B"), ("B", "T")]:
            self.play(
                arrows[(u, v)].animate.set_color(MINT).set_stroke(width=7), run_time=0.4
            )
        self.wait(1.8)

        # Augmenting path 2: S → C → T, flow = 5
        upd("Augmenting Path 2: S → C → T   (bottleneck = min(5,5) = 5)", LAVENDER)
        for u, v in [("S", "C"), ("C", "T")]:
            self.play(
                arrows[(u, v)].animate.set_color(LAVENDER).set_stroke(width=7),
                run_time=0.4,
            )
        self.wait(1.8)

        # Show max flow total
        upd("Max Flow = 6 + 5 = 11   →   by theorem, Min-Cut = 11", GOLD)
        self.wait(1.5)

        # Show the min-cut partition
        cut_line = DashedLine(
            np.array(nodes_pos["B"]) + RIGHT * 0.7 + UP * 2.5,
            np.array(nodes_pos["B"]) + RIGHT * 0.7 + DOWN * 3.0,
            color=CRIMSON,
            stroke_width=2.5,
            dash_length=0.18,
        )
        cut_lbl = Text("Min-Cut partition", font="Georgia", font_size=21, color=CRIMSON)
        cut_lbl.next_to(cut_line, RIGHT, buff=0.2)
        self.play(Create(cut_line), Write(cut_lbl), run_time=0.7)
        upd("Residual graph: S-reachable = {S,A,C}   cut-set = {(B,T),(C,T)}", CRIMSON)
        self.wait(3.5)
        self.play(FadeOut(VGroup(title, all_vg, cut_line, cut_lbl, step)), run_time=0.7)

    # ══════════════════════════════════════════
    #  7. FINAL SUMMARY TABLE
    # ══════════════════════════════════════════
    def final_summary(self):
        title = section_title(
            "Summary · Min-Cut Algorithms Compendium", "Four algorithms — one problem"
        )
        self.play(Write(title), run_time=0.8)

        headers = ["Algorithm", "Type", "Time Complexity", "Success Guarantee"]
        rows = [
            ["Karger", "Randomized", "O(n⁴ log n)", "P ≥ 2/n(n-1) per trial"],
            [
                "Karger-Stein",
                "Recursive Rand",
                "O(n² log³ n)",
                "P ≥ Ω(1/log n) per trial",
            ],
            [
                "Stoer-Wagner",
                "Deterministic",
                "O(VE + V² log V)",
                "100% — always correct",
            ],
            ["Max-Flow", "Flow-based", "O(V · VE)", "100% — with (n-1) pairs"],
        ]

        col_widths = [2.8, 2.8, 3.8, 4.2]
        row_height = 0.7
        header_color = GOLD
        row_colors = [MINT, LAVENDER, ORANGE_SOFT, TEAL]

        table_vg = VGroup()

        # Header row
        x_offsets = [0]
        for w in col_widths[:-1]:
            x_offsets.append(x_offsets[-1] + w)
        total_w = sum(col_widths)
        start_x = -total_w / 2

        for ci, (h, w) in enumerate(zip(headers, col_widths)):
            bg = Rectangle(
                width=w - 0.06,
                height=row_height - 0.05,
                fill_color="#1A2440",
                fill_opacity=1,
                stroke_color=NODE_STROKE,
                stroke_width=1.0,
            )
            bg.move_to([start_x + x_offsets[ci] + w / 2, 0, 0])
            t = Text(
                h, font="Georgia", font_size=19, color=header_color, weight=BOLD
            ).move_to(bg)
            table_vg.add(VGroup(bg, t))

        # Data rows
        for ri, row in enumerate(rows):
            y = -(ri + 1) * row_height
            rc = row_colors[ri]
            for ci, (cell, w) in enumerate(zip(row, col_widths)):
                bg = Rectangle(
                    width=w - 0.06,
                    height=row_height - 0.05,
                    fill_color="#0E1620",
                    fill_opacity=1,
                    stroke_color=EDGE_COL,
                    stroke_width=0.8,
                )
                bg.move_to([start_x + x_offsets[ci] + w / 2, y, 0])
                col = rc if ci == 0 else WHITE_SOFT
                fs = 17
                t = Text(cell, font="Georgia", font_size=fs, color=col).move_to(bg)
                table_vg.add(VGroup(bg, t))

        table_vg.next_to(title, DOWN, buff=0.7).scale(0.95)

        self.play(FadeIn(table_vg, shift=UP * 0.3), run_time=1.5)
        self.wait(2.5)

        # Closing insight
        closing = (
            VGroup(
                Text(
                    "Approximation algorithms trade certainty for speed —",
                    font="Georgia",
                    font_size=25,
                    color=WHITE_SOFT,
                ),
                Text(
                    "the right choice depends on your graph size, weights, and error tolerance.",
                    font="Georgia",
                    font_size=25,
                    color=WHITE_SOFT,
                ),
            )
            .arrange(DOWN, buff=0.2)
            .to_edge(DOWN, buff=0.45)
        )
        self.play(FadeIn(closing, shift=UP * 0.2), run_time=0.9)
        self.wait(5.0)

        # Fade to black
        self.play(FadeOut(VGroup(title, table_vg, closing)), run_time=1.2)

        end = Text("Thank you", font="Georgia", font_size=52, color=GOLD, weight=BOLD)
        sub = Text(
            "IT584 · Approximation Algorithms",
            font="Georgia",
            font_size=26,
            color=DIM_TEXT,
            slant=ITALIC,
        )
        VGroup(end, sub).arrange(DOWN, buff=0.4).move_to(ORIGIN)
        self.play(Write(end), FadeIn(sub, shift=UP * 0.2), run_time=1.5)
        self.wait(4.0)
        self.play(FadeOut(VGroup(end, sub)), run_time=1.0)
