import pdfplumber
from pathlib import Path

# Folder paths
pdf_dir = Path("//content/drive/MyDrive/dental_policy_datasets/")      # put your PDFs here
txt_dir = Path("/content/data_txt")  # extracted text
txt_dir.mkdir(exist_ok=True)

def pdf_to_text(pdf_path, txt_path):
    text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    with open(txt_path, "w", encoding="utf-8") as f:
        f.write(text)

for pdf_file in pdf_dir.glob("*.pdf"):
    out_txt = txt_dir / (pdf_file.stem + ".txt")
    pdf_to_text(pdf_file, out_txt)
    print(f"Converted: {pdf_file.name} → {out_txt.name}")
# -------- Export to JSON --------
def export_to_json(graph: ArgumentGraph, filepath: str):
    with open(filepath, "w") as f:
        json.dump(graph.dict(), f, indent=2)
    print(f"[OK] Exported ArgumentGraph to JSON: {filepath}")


# -------- Export to GraphML (Gephi compatible) --------
def export_to_graphml(graph: ArgumentGraph, filepath: str):
    G = nx.DiGraph()

    for node in graph.nodes:
        G.add_node(
            node.id,
            text=node.text,
            type=node.type,
            speaker=node.speaker
        )

    for edge in graph.edges:
        G.add_edge(
            edge.source,
            edge.target,
            relation=edge.relation
        )

    nx.write_graphml(G, filepath)
    print(f"[OK] Exported ArgumentGraph to GraphML: {filepath}")


# -------- Export to CSV --------
def export_to_csv(graph: ArgumentGraph, nodes_path: str, edges_path: str):
    # Nodes CSV
    with open(nodes_path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["id", "text", "type", "speaker"])
        for node in graph.nodes:
            writer.writerow([node.id, node.text, node.type, node.speaker])

    # Edges CSV
    with open(edges_path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["source", "target", "relation"])
        for edge in graph.edges:
            writer.writerow([edge.source, edge.target, edge.relation])

    print(f"[OK] Exported nodes to CSV: {nodes_path}")
    print(f"[OK] Exported edges to CSV: {edges_path}")


