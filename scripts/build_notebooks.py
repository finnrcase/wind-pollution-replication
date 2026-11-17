"""Create missing organizational shells only; existing notebook bytes are never changed."""
from pathlib import Path
import argparse
import nbformat as nbf
from notebook_structure import QUESTIONS, SETUP, scaffold_cells

ROOT = Path(__file__).resolve().parents[1]


def build(directory):
    directory.mkdir(parents=True, exist_ok=True)
    templates = {SETUP: [nbf.v4.new_markdown_cell(
        '# Setup and sources\n\nTODO: configure shared paths, dependencies and source references. See ../README.md.')],
        **{spec['filename']: scaffold_cells(number, nbf) for number, spec in QUESTIONS.items()}}
    templates[QUESTIONS[4]['filename']].append(nbf.v4.new_markdown_cell(
        '## Diagnostics & Robustness — 20 points\n\n'
        'Separate rubric category; not original Question 4 wording. '
        'TODO: obtain exact rubric wording and add diagnostics and sensitivity work.'))
    for name, cells in templates.items():
        path = directory / name
        if path.exists():
            print('Preserved existing:', name)
            continue
        nb = nbf.v4.new_notebook(cells=cells)
        nb.metadata.kernelspec = dict(display_name='Python (project .venv)', language='python', name='python3')
        nbf.validate(nb)
        # Exclusive creation also protects against another process creating the file.
        with path.open('x', encoding='utf-8') as stream:
            nbf.write(nb, stream)
        print('Created missing shell:', name)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir', type=Path, default=ROOT / 'notebooks',
                        help='Use a separate directory to preview blank shells. No overwrite option exists.')
    build(parser.parse_args().output_dir.resolve())
