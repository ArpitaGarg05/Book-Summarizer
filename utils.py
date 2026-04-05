# utilities: helpers that we can use multiple times anywhere
from pathlib import Path

def read_text_from_file(file_path: str) -> str:
    path = Path(file_path)
    with path.open("r", encoding="utf-8") as file:
        return file.read()
    
# Chunking logic
# chunks = 1000
def chunk_text(text: str, chunk_size: int = 1000) -> list[str]:
    # it will return chunks and each of them will be a string so altogether
    # it will reutrn a list of strings
    words = text.split(' ') # list of words from the text
    chunks = []

    i = 0
    while i < len(words):
        chunk = words[i : i + chunk_size - 1]
        chunks.append(chunk)
        i = i + chunk_size
    return chunks