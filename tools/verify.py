"""Run notebooks in fresh kernels. By default, never save over learners' files."""
import argparse
import os
import sys
from pathlib import Path
import nbformat
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parents[1]
os.environ["PATH"] = str(Path(sys.executable).parent) + os.pathsep + os.environ["PATH"]


def run(path, save):
    print(path.relative_to(ROOT), flush=True)
    notebook = nbformat.read(path, as_version=4)
    nbformat.validate(notebook)
    client = NotebookClient(notebook, timeout=180, kernel_name="python3")
    client.execute(cwd=str(path.parent))
    solution = path.parent.name == "solutions"
    checks = 0
    for cell in notebook.cells:
        if cell.cell_type != "code" or not cell.source.startswith("check("):
            continue
        checks += 1
        response = "".join(item.get("text", "") for item in cell.outputs)
        if "Correct." not in response and (solution or "Your turn." not in response):
            raise AssertionError(cell.source + "\n" + response)
    if solution and save:
        nbformat.write(notebook, path)
    return checks


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--save-solutions", action="store_true", help="Refresh worked outputs")
    parser.add_argument("--from-lesson", type=int, default=1)
    parser.add_argument("--through", type=int, default=99)
    args = parser.parse_args()
    number = total = 0
    for folder in ("lessons", "solutions"):
        for path in sorted((ROOT / folder).glob("*.ipynb")):
            if args.from_lesson <= int(path.name[:2]) <= args.through:
                total += run(path, args.save_solutions)
                number += 1
    if args.from_lesson == 1:
        for page in (ROOT / "START_HERE.ipynb", ROOT / "guide" / "ROADMAP.ipynb"):
            run(page, False)
            number += 1
    print(f"Passed {number} notebooks and {total} exercise cells.")
