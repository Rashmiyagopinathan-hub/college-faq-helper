
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
SOURCE_DIR = BASE_DIR / "official_sources"


def read_official_sources():
    """Read all official college source files."""

    sources = []

    for file_path in SOURCE_DIR.glob("*.md"):
        content = file_path.read_text(encoding="utf-8").strip()

        if content:
            sources.append({
                "title": file_path.stem.replace("_", " ").title(),
                "content": content,
                "filename": file_path.name
            })

    return sources


if __name__ == "__main__":
    sources = read_official_sources()

    print("Total source files:", len(sources))

    for source in sources:
        print("\nSource:", source["title"])
        print("File:", source["filename"])
        print("Content length:", len(source["content"]), "characters")
