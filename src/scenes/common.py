"""
Shared design tokens and helper utilities for the Randomized Min-Cut
scene-by-scene animation (IT584 Approximation Algorithms).

Each scene file in this directory imports from this module so the
visual theme and pacing stay consistent across the whole video.
"""

from manim import (
    VGroup,
    Text,
    MathTex,
    Line,
    RoundedRectangle,
    Write,
    FadeIn,
    FadeOut,
    Create,
    DOWN,
    UP,
    LEFT,
    RIGHT,
    ORIGIN,
)

# ---------------------------------------------------------------------------
# Design system
# ---------------------------------------------------------------------------
BG_COLOR = "#0D1117"       # Deep slate (GitHub dark)
NODE_COLOR = "#58A6FF"     # Soft blue
EDGE_COLOR = "#8B949E"     # Light grey (more visible than dark grey)
ACTIVE_COLOR = "#F2CC60"   # Gold
ALERT_COLOR = "#FF7B72"    # Crimson
GOOD_COLOR = "#3FB950"     # Green
MATH_COLOR = "#D2A8FF"     # Purple for formulas
TEXT_COLOR = "#E6EDF3"     # Off white
MUTED_COLOR = "#6E7681"    # Secondary text
PANEL_COLOR = "#161B22"    # Card background


# ---------------------------------------------------------------------------
# Small reusable helpers
# ---------------------------------------------------------------------------
def make_title(text: str, font_size: int = 44):
    """A chapter title that sits at the top of the frame."""
    title = Text(text, color=ACTIVE_COLOR, font_size=font_size, weight="BOLD")
    title.to_edge(UP, buff=0.6)
    underline = Line(
        LEFT * 5.5,
        RIGHT * 5.5,
        color=ACTIVE_COLOR,
        stroke_width=2,
    ).next_to(title, DOWN, buff=0.15)
    return VGroup(title, underline)


def bullet_list(lines, font_size: int = 26, buff: float = 0.45):
    """A vertical list of '->' bullet points."""
    items = VGroup()
    for line in lines:
        arrow = MathTex(r"\rightarrow", color=ACTIVE_COLOR, font_size=font_size + 6)
        body = Text(line, font_size=font_size, color=TEXT_COLOR)
        row = VGroup(arrow, body).arrange(RIGHT, buff=0.3)
        items.add(row)
    items.arrange(DOWN, aligned_edge=LEFT, buff=buff)
    return items


def info_panel(label: str, width: float = 6.0, height: float = 2.4):
    """A rounded status / commentary box with a label on top."""
    box = RoundedRectangle(
        corner_radius=0.2,
        width=width,
        height=height,
        color=ACTIVE_COLOR,
        fill_color=PANEL_COLOR,
        fill_opacity=0.9,
        stroke_width=2,
    )
    header = Text(label, font_size=22, color=ACTIVE_COLOR, weight="BOLD")
    header.next_to(box.get_top(), DOWN, buff=0.2)
    return box, header


def footer_caption(text: str):
    """A subtle caption pinned to the bottom of the frame."""
    cap = Text(text, font_size=22, color=MUTED_COLOR)
    cap.to_edge(DOWN, buff=0.4)
    return cap


def fade_everything(scene, run_time: float = 0.8):
    """Fade out every mobject currently on stage."""
    mobjects = [m for m in scene.mobjects if m is not None]
    if mobjects:
        scene.play(*[FadeOut(m) for m in mobjects], run_time=run_time)


# Convenience re-exports so scene files only need to import `common`.
__all__ = [
    "BG_COLOR",
    "NODE_COLOR",
    "EDGE_COLOR",
    "ACTIVE_COLOR",
    "ALERT_COLOR",
    "GOOD_COLOR",
    "MATH_COLOR",
    "TEXT_COLOR",
    "MUTED_COLOR",
    "PANEL_COLOR",
    "make_title",
    "bullet_list",
    "info_panel",
    "footer_caption",
    "fade_everything",
]
