from tqdm import tqdm
from pathlib import Path
import pymupdf

def load_markdown(data_path):
    documents = []

    for path in tqdm(Path(data_path).rglob("*.md")):
        text = load_document(path)

        documents.append({
            "text": text,
            "file": path.name,
            "path": str(path),
            "source": "fastapi"
        })

    return documents

def load_document(path: str|Path):
    if isinstance(path, str):
        path = Path(path)
    
    if not path.exists():
        raise ValueError("File appears to not exist")

    suffix = path.suffix
    match suffix:
        case ".txt":
            file = path.read_text(encoding="utf-8")
        case ".md":
            file = path.read_text(encoding="utf-8")
        case ".pdf":
            file = pymupdf.read(path)

if __name__ == '__main__':
    load_markdown("data/raw_docs/fastapi")
