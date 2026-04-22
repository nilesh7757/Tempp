# Ultimate Animation Plan: Randomized Min-Cut (Version 4.1 - Realistic Timing)

**Course:** Approximation Algorithm (IT584)  
**Presented by:**  
- Student Name 1: Nilesh Mori (ID: 202301473)  
- Student Name 2: Harsh Maheriya (ID: 202301470)  
**Professor:** Prof. Rachit Chaya

---

## 1. Chapter Breakdown (Realistic Pacing)

### Chapter 1: Introduction (0:00 - 0:10)
- **Visual:** University/Course logo fade-in.
- **Credits:** Names and "Under the Guidance of: Prof. Rachit Chaya" appear simultaneously.
- **Time:** 10 seconds. Quick, professional, and non-repetitive.

### Chapter 2: The Problem Statement (0:10 - 4:00)
- **Scene 2.1: Formal Definition (0:10 - 1:10)**
    - **Text:** "Let $G = (V, E)$ be an undirected, unweighted graph."
    - **Visual:** A 10-node numbered graph.
    - **Explanation:** Defining the cut set $\delta(S)$ as the edges crossing the partition.
- **Scene 2.2: Deep Explanation (1:10 - 2:40)**
    - **Concept:** Why "Minimum"? 
    - **Animation:** Moving the partition boundary across the graph to show how the count changes (3 edges $\rightarrow$ 6 edges $\rightarrow$ 2 edges).
    - **Constraint:** Sets must be non-empty.
- **Scene 2.3: The Flow Bottleneck (2:40 - 4:00)**
    - **Text:** "Global Min-Cut vs. S-T Min-Cut."
    - **Logic:** Max-Flow requires a fixed source/sink. To find a *Global* min-cut, you'd need to run Max-Flow $n-1$ times.
    - **Result:** Randomized algorithms offer a faster, more elegant alternative.

### Chapter 3: Karger's Mechanism (4:00 - 6:30)
- **Mechanism:** "Randomized Edge Contraction."
- **Rules (Slow-Mo):**
    1. **Pick (30s):** Edge $(u, v)$ flashes.
    2. **Merge (1m):** Animation of nodes $u$ and $v$ sliding together.
    3. **Multi-edges (30s):** Arcs showing parallel edges.
    4. **Self-loops (30s):** Deleting internal edges.

### Chapter 4: The Mathematical Proof (6:30 - 9:30)
- **Stage 1 (1m):** Explaining $P(E_1) \ge 1 - 2/n$.
- **Stage 2 (1.5m):** The Telescoping Product animation (numerators and denominators cancelling).
- **Stage 3 (0.5m):** Final formula: $P(\text{success}) \ge \frac{2}{n(n-1)}$.

### Chapter 5: Extensive Dry Runs (9:30 - 14:00)
- **5.1 Optimal (Dumbbell):** 1 minute.
- **5.2 Worst (Cycle):** 1 minute.
- **5.3 Medium (Random Graph):** 1 minute.
- **5.4 Random Montage:** 1.5 minutes (2 unique runs).

### Chapter 6: The Evolution & Conclusion (14:00 - 15:00)
- **Visual:** Karger-Stein tree vs Karger's flat repetitions.
- **Table:** Comparison of Success Probs and Complexity.
- **Outro:** 10s Final Message.

---

## 2. Aesthetic Standards
- **Pacing:** 0.7x logical speed for complex visuals.
- **Text-First:** All definitions appear 3 seconds before animations begin.
- **Resolution:** 1080p.
