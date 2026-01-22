from pypdf import PdfReader
from langchain.text_splitter import RecursiveCharacterTextSplitter


def load_pdf(file_path: str) -> str:
    reader = PdfReader(file_path)
    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""
    return text


def recursive_chunk_text(
    text: str,
    chunk_size: int = 500,
    chunk_overlap: int = 100
):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=[
            "\n\n",  # paragraphs
            "\n",    # lines
            ". ",    # sentences
            " ",     # words
            ""       # characters (fallback)
        ]
    )

    chunks = splitter.split_text(text)
    return chunks
