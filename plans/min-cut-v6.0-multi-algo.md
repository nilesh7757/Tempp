# Multi-Algorithm Plan: The Min-Cut Compendium (Version 8.0 - Cinematic Educator)

**Course:** IT584 - Approximation Algorithm  
**Group:** Nilesh Mori (202301473) & Harsh Maheriya (202301470)  
**Guidance:** Prof. Rachit Chaya  
**Total Target Duration:** ~15 Minutes

---

## 1. New Version 8.0 Refinements
- **Spatial Optimization:** Graphs now use the full width and height of the screen (1080p canvas) to prevent node overlapping.
- **Arrow-Based Foundation:** Instead of just text, Chapter 1 now features a large "Reference Graph" where arrows dynamically point to components (Node, Edge, Multiedge).
- **Real-Time Commentary:** During contractions, a "Status Box" explains exactly what is happening (e.g., "Node 2 merged into Super-node 1. Self-loop deleted.").
- **Deep-Dive Case Analysis:** 
    - **Dumbbell (Best Case):** Explicitly explains how "Edge Density" in cliques protects the bridge via text-animation sync.
    - **Cycle (Worst Case):** Explains why "Uniform Probability" makes any pick dangerous.

---

## 2. Updated Chapter Workflow

### Chapter 1: The Foundations [0:00 - 2:30]
- **Text:** Basics of V, E, and Multigraphs.
- **Animation:** A 15-node graph appears. 
- **Arrow Interaction:** Arrows point to node 5 ("This is a Vertex"), edge (1-2) ("This is a connection"), and a parallel edge ("This is a Multi-edge").

### Chapter 2: Karger's Contraction [2:30 - 5:30]
- **Deep Explanation:** 6 text scenes explaining the Monte-Carlo nature.
- **The Contraction:** Large-scale animation. 
- **Commentary:** A box in the corner says: "Choosing random edge... Merging... Redirecting neighbors..."

### Chapter 3: The Best Case (Dumbbell) [5:30 - 8:30]
- **Structure:** Two massive 10-node cliques on opposite sides of the screen.
- **Reasoning:** Text explains the ratio of Internal Edges vs. Bridge Edges.
- **Dry Run:** 0.5x speed. Bridge edge is highlighted in Gold to show its survival.

### Chapter 4: The Worst Case (Cycle) [8:30 - 11:30]
- **Structure:** A huge 12-node ring.
- **Reasoning:** Explains why every contraction reduces the success probability by $(1-2/n)$.
- **Dry Run:** 0.5x speed. Show one contraction and the resulting multigraph.

### Chapter 5: Advanced & Conclusion [11:30 - 15:00]
- **Karger-Stein:** Recursive tree visualization.
- **Stoer-Wagner:** Deterministic comparison.
- **Final Master Table:** Complete technical breakdown.
