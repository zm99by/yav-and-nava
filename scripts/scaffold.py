from pathlib import Path
# Folders create
script = Path(__file__)
root = script.parent.parent
docs = root / "docs"
src = root / "src/yavnava"
tests = root / "tests"
start_folders = (docs, src, tests)
# Files create
design = docs / "design.md"
bestiary = docs / "bestiary.md"
readme = root / "README.md"
init = src / "__init__.py"
start_files = { design: "# Design\n", bestiary: "# Bestiary, creatures and their myths\n", readme: "# Yav and Nava\n", init: ""}


def create_folders(folders):
    for folder in folders:
        folder.mkdir(exist_ok=True, parents=True)


def create_files(files):
    for name, value in files.items():
        if name.exists():
            print("skipped", name)
        else:
            name.write_text(value, encoding="UTF-8")
            print("created", name)


if __name__ == "__main__":
    create_folders(start_folders)
    create_files(start_files)
