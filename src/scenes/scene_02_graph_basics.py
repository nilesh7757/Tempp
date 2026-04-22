"""
Scene 2 - Graph Basics
======================

Introduces the vocabulary we need for the rest of the video:
vertices, edges, undirected graphs, and multigraphs (with parallel
edges).  A single 6-node reference graph stays on screen while
dynamic arrows point at the concept currently being explained.

Render:
    manim -qh scene_02_graph_basics.py GraphBasicsScene
"""

from manim import (
    Scene,
    Text,
    MathTex,
    VGroup,
    Graph,
    Arrow,
    Line,
    ArcBetweenPoints,
    Create,
    Write,
    FadeIn,
    FadeOut,
    Indicate,
    UP,
    DOWN,
    LEFT,
    RIGHT,
    ORIGIN,
    config,
)
import numpy as np

from common import (
    BG_COLOR,
    NODE_COLOR,
    EDGE_COLOR,
    ACTIVE_COLOR,
    ALERT_COLOR,
    TEXT_COLOR,
    MUTED_COLOR,
    make_title,
    bullet_list,
    fade_everything,
)

config.background_color = BG_COLOR
config.frame_width = 16
config.frame_height = 9


class GraphBasicsScene(Scene):
    def construct(self):
        title = make_title("Chapter 1 : Graphs, Nodes, Edges")
        self.play(FadeIn(title), run_time=1.5)
        self.wait(0.4)

        # ---- 1. Formal definition slide ---------------------------------
        definition = MathTex(
            r"G \;=\; (V, \; E)",
            font_size=68,
            color=ACTIVE_COLOR,
        )
        definition.move_to(UP * 1.3)

        explain = bullet_list(
            [
                "V  -  the set of Vertices (nodes, points)",
                "E  -  the set of Edges (pairs of vertices)",
                "Undirected:   an edge {u, v} has no arrow",
                "Multigraph:   two nodes may share several edges",
            ],
            font_size=26,
        )
        explain.next_to(definition, DOWN, buff=0.8).shift(LEFT * 0.5)

        self.play(Write(definition), run_time=2.0)
        self.wait(0.8)
        for row in explain:
            self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=1.1)
            self.wait(0.6)
        self.wait(2.0)
        self.play(FadeOut(definition), FadeOut(explain), run_time=1.0)

        # ---- 2. Reference graph -----------------------------------------
        nodes = [1, 2, 3, 4, 5, 6]
        edges = [(1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 1), (2, 5), (3, 6)]
        g = Graph(
            nodes,
            edges,
            labels=True,
            layout="circular",
            vertex_config={
                "radius": 0.42,
                "color": NODE_COLOR,
                "fill_opacity": 1.0,
            },
            edge_config={"stroke_color": EDGE_COLOR, "stroke_width": 5},
        ).scale(1.7)
        g.shift(DOWN * 0.3)

        self.play(Create(g), run_time=2.5)
        self.wait(1.0)

        # ---- 3. Arrow pointing at a vertex ------------------------------
        v_target = g.vertices[1].get_center()
        v_arrow = Arrow(
            start=LEFT * 6 + UP * 2.8,
            end=v_target + LEFT * 0.4 + UP * 0.1,
            color=ACTIVE_COLOR,
            buff=0.1,
        )
        v_label = (
            VGroup(
                Text("Vertex", color=ACTIVE_COLOR, font_size=30, weight="BOLD"),
                Text("a single node of the graph", color=TEXT_COLOR, font_size=22),
            )
            .arrange(DOWN, aligned_edge=LEFT, buff=0.15)
            .next_to(v_arrow.get_start(), UP, buff=0.1)
        )
        self.play(Create(v_arrow), FadeIn(v_label), run_time=1.2)
        self.play(Indicate(g.vertices[1], color=ACTIVE_COLOR, scale_factor=1.4))
        self.wait(1.5)

        # ---- 4. Arrow pointing at an edge -------------------------------
        e_key = (3, 4)
        e_target = g.edges[e_key].get_center()
        e_arrow = Arrow(
            start=RIGHT * 6 + DOWN * 2.8,
            end=e_target + RIGHT * 0.3 + DOWN * 0.1,
            color=ACTIVE_COLOR,
            buff=0.1,
        )
        e_label = (
            VGroup(
                Text("Edge", color=ACTIVE_COLOR, font_size=30, weight="BOLD"),
                Text("a pair connecting two vertices", color=TEXT_COLOR, font_size=22),
            )
            .arrange(DOWN, aligned_edge=LEFT, buff=0.15)
            .next_to(e_arrow.get_start(), DOWN, buff=0.1)
        )
        self.play(
            g.edges[e_key].animate.set_color(ACTIVE_COLOR).set_stroke(width=9),
            Create(e_arrow),
            FadeIn(e_label),
            run_time=1.3,
        )
        self.wait(1.5)

        # ---- 5. Parallel edge -> multigraph -----------------------------
        p_start = g.vertices[5].get_center()
        p_end = g.vertices[6].get_center()
        dist = float(np.linalg.norm(p_start - p_end))
        parallel = ArcBetweenPoints(
            p_start, p_end, radius=dist * 1.1, color=ALERT_COLOR, stroke_width=6
        )
        m_arrow = Arrow(
            start=RIGHT * 5.5 + UP * 2.8,
            end=parallel.get_center() + RIGHT * 0.3,
            color=ALERT_COLOR,
            buff=0.15,
        )
        m_label = (
            VGroup(
                Text("Multiedge", color=ALERT_COLOR, font_size=30, weight="BOLD"),
                Text("multiple edges between the same pair", color=TEXT_COLOR, font_size=22),
                Text("central to Karger's contraction step", color=MUTED_COLOR, font_size=20),
            )
            .arrange(DOWN, aligned_edge=LEFT, buff=0.12)
            .next_to(m_arrow.get_start(), UP, buff=0.1)
        )
        self.play(Create(parallel), Create(m_arrow), FadeIn(m_label), run_time=1.4)
        self.wait(2.2)

        # ---- 6. Closing line --------------------------------------------
        closing = Text(
            "These three primitives are all we need.",
            color=TEXT_COLOR,
            font_size=28,
        ).to_edge(DOWN, buff=0.35)
        self.play(FadeIn(closing), run_time=1.2)
        self.wait(2.5)

        fade_everything(self)
