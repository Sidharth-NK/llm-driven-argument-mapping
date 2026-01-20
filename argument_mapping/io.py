from __future__ import annotations

import json
import csv
from pathlib import Path

import networkx as nx
import pdfplumber

from argument_mapping.schemas import ArgumentGraph


def pdf_to_text(pdf_path: Path, txt_path: Path):
    text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"

    txt_path.parent.mkdir(parents=True, exist_ok=True)
    txt_path.write_text(text, encoding="utf-8")


# -------- Export to JSON --------
def export_to_json(graph: ArgumentGraph, filepath: Path):
    filepath.parent.mkdir(parents=True, exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(graph.dict(), f, indent=2)


# -------- Export to GraphML (Gephi compatible) --------
def export_to_graphml(graph: ArgumentGraph, filepath: Path):
    filepath.parent.mkdir(parents=True, exist_ok=True)

    G = nx.DiGraph()

    for node in graph.nodes:
        G.add_node(
            node.id,
            text=node.text,
            type=node.type,
            speaker=node.speaker,
        )

    for edge in graph.edges:
        G.add_edge(
            edge.source,
            edge.target,
            relation=edge.relation,
        )

    nx.write_graphml(G, filepath)


# -------- Export to CSV --------
def export_to_csv(graph: ArgumentGraph, nodes_path: Path, edges_path: Path):
    nodes_path.parent.mkdir(parents=True, exist_ok=True)
    edges_path.parent.mkdir(parents=True, exist_ok=True)

    with open(nodes_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["id", "text", "type", "speaker"])
        for node in graph.nodes:
            writer.writerow([node.id, node.text, node.type, node.speaker])

    with open(edges_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["source", "target", "relation"])
        for edge in graph.edges:
            writer.writerow([edge.source, edge.target, edge.relation])
