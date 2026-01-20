from pathlib import Path
from argument_mapping.io import pdf_to_text, export_to_graphml
from argument_mapping.extraction import extract_arguments_llm
from argument_mapping.backends.hf import hf_llm_backend

def main():
    import argparse

    parser = argparse.ArgumentParser(
        description="Extract argument graphs from policy documents"
    )
    parser.add_argument("--pdf", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)

    args = parser.parse_args()

    tmp_txt = args.out.with_suffix(".txt")

    pdf_to_text(args.pdf, tmp_txt)
    text = tmp_txt.read_text(encoding="utf-8")

    graph = extract_arguments_llm(text, hf_llm_backend)
    export_to_graphml(graph, args.out)
