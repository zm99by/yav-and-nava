from pathlib import Path

script = Path(__file__)
root = script.parent.parent
docs = root / "docs"
src = root / "src/yavnava"
tests = root / "tests"

start_folders = (docs, src, tests)

def create_folders(folders):
    for folder in folders:
        folder.mkdir(exist_ok=True, parents=True)

create_folders(start_folders)

