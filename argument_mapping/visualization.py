from __future__ import annotations
from argument_mapping.schemas import ArgumentGraph

# -------- Visual Mappings --------
STAKEHOLDER_COLORS = {
    "Industry": "#1f77b4",
    "Clinicians": "#d62728",
    "Regulators": "#2ca02c",
    "General": "#9467bd",
    "Unknown": "#7f7f7f"
}

NODE_SHAPES = {
    "claim": "o",        # circle
    "premise": "s",      # square
    "conclusion": "^"    # triangle
}

EDGE_COLORS = {
    "attacks": "red",
    "supports": "green"
}

# -------- Polished Visualization --------
def visualize_argument_graph_polished(graph: ArgumentGraph):
    G = nx.DiGraph()

    for node in graph.nodes:
        G.add_node(
            node.id,
            label=f"{node.id}\n{node.speaker}",
            type=node.type,
            speaker=node.speaker or "Unknown"
        )

    for edge in graph.edges:
        G.add_edge(
            edge.source,
            edge.target,
            relation=edge.relation
        )

    pos = nx.spring_layout(G, seed=42)

    plt.figure(figsize=(12, 8))

    # Draw nodes by type (shape)
    for node_type, shape in NODE_SHAPES.items():
        nodes_of_type = [
            n for n, d in G.nodes(data=True)
            if d["type"] == node_type
        ]

        node_colors = [
            STAKEHOLDER_COLORS.get(G.nodes[n]["speaker"], "#7f7f7f")
            for n in nodes_of_type
        ]

        nx.draw_networkx_nodes(
            G,
            pos,
            nodelist=nodes_of_type,
            node_shape=shape,
            node_color=node_colors,
            node_size=3000,
            alpha=0.9
        )

    # Draw edges by relation
    for relation, color in EDGE_COLORS.items():
        edges_of_type = [
            (u, v) for u, v, d in G.edges(data=True)
            if d["relation"] == relation
        ]

        nx.draw_networkx_edges(
            G,
            pos,
            edgelist=edges_of_type,
            edge_color=color,
            width=2
        )

    # Labels
    labels = nx.get_node_attributes(G, "label")
    nx.draw_networkx_labels(G, pos, labels, font_size=9)

    plt.title("Polished Argument Network (Stakeholders & Relations)")
    plt.axis("off")
    plt.show()


