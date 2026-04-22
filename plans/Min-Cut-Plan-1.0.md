# Ultimate Animation Plan: Randomized Min-Cut (15 Minutes)

**Course:** Approximation Algorithm (IT584)  
**Presented by:**  
- Student Name 1: Nilesh Mori (ID: 202301473)  
- Student Name 2: Harsh Maheriya (ID: 202301470)
Professor Name: Prof.Rachit Chaya

---

## 1. Visual & Aesthetic Standards
- **Background:** Midnight Blue / Slate Grey (Professional Dark Mode).
- **Nodes:** Light Blue with White borders.
- **Highlights:** Gold / Yellow for active elements, Crimson for deletions.
- **Pacing:** 0.7x "Slow-Mo" feel. 
- **Workflow:** **Text Explanation** (3-5 sec) -> **Animation** -> **Result Text** (2 sec).

---

## 2. Chapter Breakdown (Storyboard)

### Chapter 1: Introduction & Credits (0:00 - 0:10)
- **Visual:** Smooth fade-in of the University/Course logo.
- **Text:** 
    - "IT584: Approximation Algorithm"
    - "Project: Randomized Min-Cut"
- **Credits Card:** 
    - "Nilesh Mori (202301473)"
    - "Harsh Maheriya (202301470)"
- **Hook:** Animated graph with edges flickering and disappearing until it splits into two.
- Professor:Prof.Rachit Chaya

### Chapter 2: The Min-Cut Problem (0:10 - 3:30)
- **Concept:** What is a "Cut"?
- **Text First:** "A cut is a partition of vertices into two non-empty sets, S and V-S."
- **Animation:** A 10-node graph with numbers. A dashed line moves across, turning crossing edges Red.
- **Text First:** "The Min-Cut is the partition with the minimum number of crossing edges."
- **Comparison:** Briefly explain the Max-Flow Min-Cut Theorem (Deterministic approach). Highlight that we are finding a *Global* Min-Cut.

### Chapter 3: Karger's Algorithm - The Mechanism (3:30 - 6:00)
- **Text First:** "The Fundamental Operation: Edge Contraction."
- **Deep Dive (Slow Motion):**
    1. **Rule 1:** Pick edge (u, v) uniformly at random. (Edge flashes gold).
    2. **Rule 2:** Merge u and v into a 'Super-Node'. (Nodes slide together slowly).
    3. **Rule 3:** Parallel edges stay. (Two edges to a neighbor become a thicker line or two distinct arcs).
    4. **Rule 4:** Remove self-loops. (The edge between u and v disappears).
- **Text First:** "Repeat this until only 2 nodes remain."

### Chapter 4: The Mathematical Proof (6:00 - 9:00)
- **Formula 1:** $P(E_1) = 1 - k/m$.
- **Explanation:** "Since $m \ge nk/2$, the probability of failing in Step 1 is at most $2/n$."
- **The Telescoping Product:** 
    - Show: $P(S) \ge (1 - \frac{2}{n})(1 - \frac{2}{n-1})\dots(1 - \frac{2}{3})$
    - **Animation:** Numerators and denominators from the fractions slide and cancel each other out one by one.
- **Result:** $P(\text{success}) \ge \frac{2}{n(n-1)}$.
- **Text:** "This is roughly $1/n^2$. To succeed, we must repeat $n^2 \ln n$ times."

### Chapter 5: Dry Runs (9:00 - 13:30)
*Each dry run follows the "Text Reason -> Slow Animation" pattern.*

- **1. Optimal Case (The Dumbbell Graph):**
    - **Reasoning:** Two dense cliques connected by 1 edge. 
    - **Animation:** The random choice almost always picks an edge *inside* a clique, leaving the bridge safe.
- **2. Worst Case (The Cycle Graph $C_n$):**
    - **Reasoning:** Every edge is a potential min-cut. 
    - **Animation:** Show how picking almost any edge early "destroys" the target min-cut.
- **3. Medium Case (Random Graph):**
    - **Reasoning:** Average connectivity.
- **4. Random Case A & B:**
    - Fast but clear real-time simulations of the algorithm running on unstructured data.

### Chapter 6: Beyond Karger (13:30 - 15:00)
- **Karger-Stein:** Explain the "Recursion" trick. 
    - **Text:** "Branching after $n/\sqrt{2}$ nodes increases success probability to $\Omega(1/\log n)$."
- **Deterministic Competitors:**
    - **Stoer-Wagner:** Global min-cut without flow.
    - **Gomory-Hu Tree:** All-pairs min-cut.
- **Conclusion:** Summary of why randomization is powerful for Approximation.

---

## 3. Technical Requirements
- **Language:** Python (Manim Community Edition).
- **Libraries:** `manim`, `networkx`, `numpy`.
- **Quality:** 1080p, 60fps (Rendered at 0.7x logical speed).
