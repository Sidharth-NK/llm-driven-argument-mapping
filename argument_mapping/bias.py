from __future__ import annotations
from argument_mapping.schemas import ArgumentGraph


def stakeholder_bias_analysis(graph: ArgumentGraph):
    """
    Computes descriptive bias statistics from an ArgumentGraph.
    """

    # Index nodes by ID
    node_lookup = {node.id: node for node in graph.nodes}

    # Initialize counters
    stakeholder_stats = defaultdict(lambda: {
        "claims": 0,
        "premises": 0,
        "conclusions": 0,
        "supports": 0,
        "attacks": 0
    })

    interaction_matrix = defaultdict(lambda: defaultdict(int))

    # Count node types per stakeholder
    for node in graph.nodes:
        stakeholder = node.speaker or "Unknown"
        stakeholder_stats[stakeholder][f"{node.type}s"] += 1

    # Count edge relations per stakeholder
    for edge in graph.edges:
        source_node = node_lookup.get(edge.source)
        target_node = node_lookup.get(edge.target)

        if not source_node or not target_node:
            continue

        src_stakeholder = source_node.speaker or "Unknown"
        tgt_stakeholder = target_node.speaker or "Unknown"

        stakeholder_stats[src_stakeholder][edge.relation] += 1
        interaction_matrix[src_stakeholder][tgt_stakeholder] += 1

    # Convert to DataFrame for readability
    df = pd.DataFrame.from_dict(stakeholder_stats, orient="index").fillna(0)

    return df, interaction_matrix
