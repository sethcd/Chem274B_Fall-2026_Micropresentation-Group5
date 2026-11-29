import matplotlib.pyplot as plt
import networkx as nx


def visualize_debruijn(graph: dict[str, list[str]]) -> None:
    """
    Visualize a De Bruijn graph using NetworkX.
    """

    # create a directed multigraph from the adjacency list
    G = nx.MultiDiGraph()

    for node, neighbors in graph.items():
        G.add_node(node)

        for neighbor in neighbors:
            G.add_edge(node, neighbor)

    # determine node positions using an undirected graph
    position = nx.spring_layout(
        nx.Graph(G),
        seed=137472,
        k=1.5,
        iterations=500,
    )

    # flip the graph horizontally
    for node in position:
        position[node][0] *= -1

    # create the canvas
    fig, ax = plt.subplots(figsize=(16, 9))
    plt.subplots_adjust(left=0.03, right=0.97, top=0.95, bottom=0.12)

    # draw rectangular nodes
    for node in G.nodes():
        # determine color based on incoming and outgoing edges
        difference = G.out_degree(node) - G.in_degree(node)

        if difference == 1:
            color = "lightgreen"

        elif difference == -1:
            color = "lightcoral"

        else:
            color = "lightblue"

        # get the position of the node
        x, y = position[node]

        # draw the node and its label
        ax.text(
            x,
            y,
            node,
            fontsize=10,
            fontweight="bold",
            ha="center",
            va="center",
            bbox={
                "boxstyle": "square,pad=0.3",
                "facecolor": color,
                "edgecolor": "black",
            },
            zorder=3,
        )

    # draw directed edges and store their k-mer labels
    edge_labels = {}

    for u, v, key in G.edges(keys=True):
        # curve parallel edges so they can be distinguished
        radius = key * 0.2

        # reconstruct the k-mer from the connected nodes
        edge_labels[(u, v, key)] = u + v[-1]

        nx.draw_networkx_edges(
            G,
            position,
            ax=ax,
            edgelist=[(u, v, key)],
            arrows=True,
            arrowstyle="-|>",
            arrowsize=12,
            width=1.5,
            node_size=0,
            min_source_margin=12,
            min_target_margin=12,
            connectionstyle=f"arc3,rad={radius}",
        )

    # display the k-mer labels on the edges
    nx.draw_networkx_edge_labels(
        G,
        position,
        edge_labels=edge_labels,
        font_size=8,
        font_color="darkgreen",
        rotate=False,
        verticalalignment="bottom",
        bbox={"facecolor": "none", "edgecolor": "none"},
        ax=ax,
    )

    # display the completed graph
    ax.set_title("E. coli De Bruijn Graph")
    ax.set_axis_off()
    plt.show()
