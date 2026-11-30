import sys

import networkx as nx

from assemble_sequence import assemble_sequence
from de_bruijn_graph import build_debruijn_graph
from find_eulerian_path import find_eulerian_path, has_eulerian_degrees
from read_fasta import read_fasta
from visualize_debruijn import visualize_debruijn


def main():
    filename = sys.argv[1]
    k = int(sys.argv[2])

    # use one experimental read for easy demonstration
    reads = read_fasta(filename)[:1]

    graph = build_debruijn_graph(reads, k)

    # show graph information
    total_edges = sum(len(neighbors) for neighbors in graph.values())
    print(f"Number of reads: {len(reads)}")
    print(f"K-mer size: {k}")
    print(f"Number of nodes: {len(graph)}")
    print(f"Number of edges: {total_edges}")

    # check graph connectivity
    G = nx.DiGraph(graph)

    components = nx.number_weakly_connected_components(G)

    print(f"Connected components: {components}")
    print(f"Valid Eulerian degrees: {has_eulerian_degrees(graph)}")

    # prevent huge recursive searches
    if total_edges > 200:
        print("Graph too large.")
        return

    # find the eulerian path
    path = find_eulerian_path(graph)
    if not path:
        print("No Eulerian path found.")
        return
    print(f"The eulerian path is: {path}")

    # Assemble the final sequence
    assembled_seq = assemble_sequence(path)
    print(f"The assembled sequence is {assembled_seq}")

    print(f"Original sequence: {reads[0]}")
    print(f"Exact match: {assembled_seq == reads[0]}")

    # visualize only the small graphs
    if len(graph) <= 50:
        visualize_debruijn(graph)


if __name__ == "__main__":
    main()
