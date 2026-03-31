from src.ingest import load_text_file, chunk_text

def test_chunking():
    text = "This is a test for chunking logic in semantic finder."
    chunks = chunk_text(text, chunk_size=10, overlap=2)

    assert len(chunks) > 1


def test_loading():
    text = load_text_file("data/sample.txt")
    assert len(text) > 0