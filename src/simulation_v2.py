import random
import networkx as nx
import copy
import math
import json

def karger_min_cut(graph, target_cut_edges=None):
    G = copy.deepcopy(graph)
    while G.number_of_nodes() > 2:
        edges = list(G.edges(data=True))
        u, v, data = random.choice(edges)
        
        # Contract v into u
        v_neighbors = list(G.neighbors(v))
        for neighbor in v_neighbors:
            if neighbor != u:
                # Add all edges from v-neighbor to u-neighbor
                for _, _, d in list(G.edges(v, data=True)):
                    if _ == neighbor or (neighbor == v and _ == neighbor): # neighbor check
                         pass
                
                # Correct multiedge transfer
                for _, nbr, d in list(G.edges(v, data=True)):
                    if nbr != u:
                        G.add_edge(u, nbr, **d)
        G.remove_node(v)
    
    final_edges = G.edges(data=True)
    cut_size = len(final_edges)
    
    found_target = True
    if target_cut_edges:
        current_ids = [d.get('id') for _, _, d in final_edges]
        for tid in target_cut_edges:
            if tid not in current_ids:
                found_target = False
                break
    return cut_size, found_target

def karger_stein(graph, target_cut_edges=None):
    n = graph.number_of_nodes()
    if n <= 6:
        return karger_min_cut(graph, target_cut_edges)
    
    t = math.ceil(1 + n / math.sqrt(2))
    
    # Simple contraction helper
    def fast_contract(g, limit):
        gc = copy.deepcopy(g)
        while gc.number_of_nodes() > limit:
            edges = list(gc.edges())
            u, v = random.choice(edges)
            for nbr in list(gc.neighbors(v)):
                if nbr != u:
                    for _, _, d in gc.edges(v, data=True):
                        if _ == nbr: gc.add_edge(u, nbr, **d)
            gc.remove_node(v)
        return gc

    # Branch 1
    G1 = fast_contract(graph, t)
    s1, f1 = karger_stein(G1, target_cut_edges)
    
    # Branch 2
    G2 = fast_contract(graph, t)
    s2, f2 = karger_stein(G2, target_cut_edges)
    
    if s1 < s2: return s1, f1
    if s2 < s1: return s2, f2
    return s1, f1 or f2

def prepare_graph(nx_graph):
    MG = nx.MultiGraph()
    for i, (u, v) in enumerate(nx_graph.edges()):
        MG.add_edge(u, v, id=i)
    return MG

def run_benchmarks():
    results = {}
    
    # 1. Optimal Case: Dumbbell (K10 -- bridge -- K10)
    K10_a = nx.complete_graph(10)
    K10_b = nx.complete_graph(10)
    D = nx.disjoint_union(K10_a, K10_b)
    D.add_edge(0, 10) # bridge
    MD = prepare_graph(D)
    bridge_id = list(MD.edges(data=True))[-1][2]['id']
    
    print("Simulating Optimal Case...")
    results['optimal'] = run_simulations(MD, [bridge_id], 1000)

    # 2. Worst Case: Cycle C_10
    C10 = nx.cycle_graph(10)
    MC = prepare_graph(C10)
    target_c = [0, 1] # specific min-cut
    print("Simulating Worst Case...")
    results['worst'] = run_simulations(MC, target_c, 1000)

    # 3. Medium Case: Random Graph G(20, 0.3)
    G_mid = nx.gnp_random_graph(20, 0.3, seed=42)
    while not nx.is_connected(G_mid):
        G_mid = nx.gnp_random_graph(20, 0.3)
    MM = prepare_graph(G_mid)
    # Get a min cut size using networkx to compare
    true_min_cut_size = nx.cut_size(G_mid, nx.minimum_node_cut(G_mid)) # This is node cut, let's use edge_connectivity
    true_min_cut_val = nx.edge_connectivity(G_mid)
    print(f"Simulating Medium Case (Min Cut Size {true_min_cut_val})...")
    
    # For medium, just check if it finds ANY min cut size
    results['medium'] = run_simulations_size_only(MM, true_min_cut_val, 500)

    with open('simulation_results.json', 'w') as f:
        json.dump(results, f, indent=4)
    print("Results saved to simulation_results.json")

def run_simulations(G, target, iterations):
    k_success = 0
    ks_success = 0
    for _ in range(iterations):
        if karger_min_cut(G, target)[1]: k_success += 1
        if karger_stein(G, target)[1]: ks_success += 1
    return {"karger": k_success/iterations, "karger_stein": ks_success/iterations}

def run_simulations_size_only(G, min_val, iterations):
    k_success = 0
    ks_success = 0
    for _ in range(iterations):
        if karger_min_cut(G)[0] == min_val: k_success += 1
        if karger_stein(G)[0] == min_val: ks_success += 1
    return {"karger": k_success/iterations, "karger_stein": ks_success/iterations}

if __name__ == "__main__":
    run_benchmarks()
