# llm-driven-argument-mapping
This is my local repo of this project. This will be later on pushed into the main repo of this project (created by  GIND123)

# Usage
## 1. Installation
Clone the repo and install the package based on the commands below
``` bash
git clone https://github.com/<your-username>/llm-driven-argument-mapping.git
cd llm-driven-argument-mapping
pip install -e .
```
**Note**: the -e is used for giving editing access to the package.

## 2. Verify Installation
Check if CLI inteface is available
```bash
argmap --help
```
You should be most probably seeing this output
```text
usage: argmap [-h] --pdf PDF --out OUT
Extract argument graphs from policy documents
```
## 3. Run argument extraction on a PDF
Provide a policy document in PDF format and specify an output file:
```bash
argmap --pdf fda_policy.pdf --out fda_policy.graphml
```
This will
- Extract text from the PDF
- Automatically chunk long documents to fit the LLM context window
- Extract an argument graph using a local HuggingFace model
- Export the result as a GraphML file

## 4. Supported Output formats
- **GraphML** (.graphml) — for visualization in tools like Gephi
- **JSON** — structured argument graph
- **CSV** — node and edge tables

## 5. Visualisaing Results
The generated .graphml file can be opened in network visualization tools such as Gephi.
Each node includes:
- argument text
- type (claim, premise, conclusion)
- speaker / stakeholder (if inferred)
Each edge includes:
- relation (supports or attacks)

## 6. Using as python library
```python
from argument_mapping.extraction import extract_arguments_llm
from argument_mapping.backends.hf import hf_llm_backend

text = "Regulators argue that AI systems must be audited for safety."
graph = extract_arguments_llm(text, hf_llm_backend)

print(len(graph.nodes), len(graph.edges))
```
### requirements
- Python 3.9 – 3.11
- CPU or GPU (GPU recommended for faster inference)
- No API keys required (fully offline inference)
