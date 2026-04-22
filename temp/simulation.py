import random
import networkx as nx
import copy
import math

def karger_min_cut(graph, target_cut_edges=None):
    """
    Returns (cut_size, found_target)
    """
    G = copy.deepcopy(graph)
    # Map edges to IDs if we want to track a specific cut
    # For simplicity, we'll just check if any edge in target_cut_edges was contracted
    
    while G.number_of_nodes() > 2:
        edges = list(G.edges(data=True))
        u, v, data = random.choice(edges)
        
        # If we contract an edge that is in our target min-cut, we "lose" that specific cut
        if target_cut_edges and data.get('id') in target_cut_edges:
            # We don't stop, we just know this run won't find THAT specific cut
            pass
            
        # Contract
        for neighbor in list(G.neighbors(v)):
            if neighbor != u:
                num_edges = G.number_of_edges(v, neighbor)
                # Transfer edges with their data
                for _, _, edge_data in G.edges(v, data=True):
                    if _ == neighbor or _ == v: # this is slightly wrong in logic, let's fix
                        pass
                
                # Correct way to transfer multiedges with data:
                v_edges = list(G.edges(v, data=True))
                for _, nbr, d in v_edges:
                    if nbr != u:
                        G.add_edge(u, nbr, **d)
        
        G.remove_node(v)
    
    remaining_nodes = list(G.nodes())
    final_edges = G.edges(data=True)
    cut_size = len(final_edges)
    
    found_target = True
    if target_cut_edges:
        # The target cut is found if all edges in target_cut_edges are still there
        current_edge_ids = [d.get('id') for _, _, d in final_edges]
        for tid in target_cut_edges:
            if tid not in current_edge_ids:
                found_target = False
                break
                
    return cut_size, found_target

def karger_stein(graph, target_cut_edges=None):
    n = graph.number_of_nodes()
    if n <= 6:
        # Brute force or just run Karger
        return karger_min_cut(graph, target_cut_edges)
    
    t = math.ceil(1 + n / math.sqrt(2))
    
    # Branch 1
    G1 = contract_to(graph, t)
    res1_size, res1_target = karger_stein(G1, target_cut_edges)
    
    # Branch 2
    G2 = contract_to(graph, t)
    res2_size, res2_target = karger_stein(G2, target_cut_edges)
    
    if res1_size < res2_size:
        return res1_size, res1_target
    elif res2_size < res1_size:
        return res2_size, res2_target
    else:
        return res1_size, res1_target or res2_target

def contract_to(graph, t):
    G = copy.deepcopy(graph)
    while G.number_of_nodes() > t:
        edges = list(G.edges())
        u, v = random.choice(edges)
        # Simplified contraction for the recursive part
        for neighbor in list(G.neighbors(v)):
            if neighbor != u:
                for _, _, d in G.edges(v, data=True):
                    if _ == neighbor:
                        G.add_edge(u, neighbor, **d)
        G.remove_node(v)
    return G

def prepare_graph(nx_graph):
    MG = nx.MultiGraph()
    for i, (u, v) in enumerate(nx_graph.edges()):
        MG.add_edge(u, v, id=i)
    return MG

def run_simulations(G, target_cut_edges, iterations=100, algo=karger_min_cut):
    successes = 0
    for _ in range(iterations):
        size, found = algo(G, target_cut_edges)
        if found:
            successes += 1
    return successes / iterations

if __name__ == "__main__":
    # 1. Cycle Graph C_8. Target a SPECIFIC min-cut (any 2 edges).
    n = 8
    C = nx.cycle_graph(n)
    MC = prepare_graph(C)
    target = [0, 1] # Two specific edges in the cycle
    
    print(f"Algorithm: Karger's Basic")
    prob = run_simulations(MC, target, 1000, karger_min_cut)
    expected = 2 / (n * (n-1))
    print(f"Cycle C_8 (Specific Cut): Observed={prob:.4f}, Expected={expected:.4f}")
    
    # 2. Karger-Stein on the same graph
    print(f"\nAlgorithm: Karger-Stein")
    prob_ks = run_simulations(MC, target, 500, karger_stein)
    print(f"Cycle C_8 (Specific Cut): Observed={prob_ks:.4f}")

    # 3. Dumbbell Graph
    K5 = nx.complete_graph(5)
    K5_2 = nx.complete_graph(5)
    D = nx.disjoint_union(K5, K5_2)
    D.add_edge(0, 5) # The bridge
    MD = prepare_graph(D)
    bridge_id = list(MD.edges(data=True))[-1][2]['id']
    
    print(f"\nDumbbell Graph Bridge Cut:")
    prob_d = run_simulations(MD, [bridge_id], 1000, karger_min_cut)
    print(f"Karger Basic: {prob_d:.4f}")
