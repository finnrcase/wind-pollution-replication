"""Validate question notebooks and run executable code in independent fresh kernels.

Exit codes: 0 = requested checks passed; 1 = validation/execution failure;
2 = structure validated but execution/content verification is blocked by missing inputs.
Execution is in memory: saved notebook outputs and review records are never overwritten.
"""
from pathlib import Path
import argparse
import ast
import json
import os
import re
import sys

import nbformat
from IPython.core.inputtransformer2 import TransformerManager
from jupyter_client import KernelManager
from jupyter_client.kernelspec import KernelSpecManager
from nbclient import NotebookClient

from notebook_structure import EXPECTED_NOTEBOOKS, QUESTIONS, STATUSES

ROOT = Path(__file__).resolve().parents[1]


def validate_notebook(path):
    nb = nbformat.read(path, as_version=4)
    nbformat.validate(nb)
    for index, cell in enumerate(nb.cells):
        if cell.cell_type == 'code':
            source = TransformerManager().transform_cell(cell.source)
            compile(source, f'{path.name}:cell {index + 1}', 'exec')
    question = next((number for number, spec in QUESTIONS.items()
                     if path.name == spec['filename']), None)
    if question is not None:
        if not nb.cells or nb.cells[0].cell_type != 'markdown':
            raise ValueError(f'{path.name}: first cell must be an editable Markdown header')
        header = nb.cells[0].source
        for field in ('Question number and title', 'Owner', 'Assigned reviewer', 'Reviewed by', 'Review date', 'Status'):
            if not re.search(rf'^{re.escape(field)}: \S.*$', header, re.MULTILINE):
                raise ValueError(f'{path.name}: missing header field {field}')
        status = re.search(r'^Status: (.+)$', header, re.MULTILINE).group(1).strip()
        if status not in STATUSES:
            raise ValueError(f'{path.name}: invalid status {status!r}')
        for field in ('Reviewed by', 'Review date'):
            value = re.search(rf'^{field}: (.+)$', header, re.MULTILINE).group(1).strip()
            if status == 'Complete' and value in ('—', '-', 'Unassigned'):
                raise ValueError(f'{path.name}: Complete requires an actual reviewer and date')
        markdown = '\n'.join(cell.source for cell in nb.cells if cell.cell_type == 'markdown')
        for section in ('## Assignment instructions', '## Points', '## Inputs needed',
                        '## Outputs expected', '## Completion checklist', '## Responses'):
            if section not in markdown:
                raise ValueError(f'{path.name}: missing section {section}')
        if question == 4 and '## Diagnostics & Robustness — 20 points' not in markdown:
            raise ValueError('Question 4 must keep the separate 20-point rubric category')
    return nb


def executable_cells(nb):
    return [cell for cell in nb.cells if cell.cell_type == 'code'
            and ast.parse(TransformerManager().transform_cell(cell.source)).body]


def kernel_manager():
    for variable, directory in (('IPYTHONDIR', 'ipython'), ('JUPYTER_RUNTIME_DIR', 'jupyter-runtime'),
                                ('MPLCONFIGDIR', 'matplotlib')):
        os.environ[variable] = str(ROOT / '.venv' / directory)
    kernel_dir = ROOT / '.venv/share/jupyter/kernels/python3'
    kernel_dir.mkdir(parents=True, exist_ok=True)
    (kernel_dir / 'kernel.json').write_text(json.dumps({
        'argv': [sys.executable, '-m', 'ipykernel_launcher', '-f', '{connection_file}'],
        'display_name': 'Python (project .venv)', 'language': 'python',
    }), encoding='utf-8')
    return KernelSpecManager(kernel_dirs=[str(kernel_dir.parent)])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--validate-only', action='store_true', help='Validate structure and code syntax without executing.')
    parser.add_argument('--cwd', choices=('notebooks', 'root'), default='notebooks',
                        help='Fresh-kernel working directory; use root to check path portability.')
    args = parser.parse_args()
    actual = {path.name for path in (ROOT / 'notebooks').glob('*.ipynb')}
    if actual != set(EXPECTED_NOTEBOOKS):
        print('FAIL: notebook set differs. Missing:', sorted(set(EXPECTED_NOTEBOOKS) - actual),
              'Unexpected:', sorted(actual - set(EXPECTED_NOTEBOOKS)))
        return 1
    validated = []
    for name in EXPECTED_NOTEBOOKS:
        path = ROOT / 'notebooks' / name
        try:
            nb = validate_notebook(path)
        except Exception as exc:
            print(f'FAIL: {name}: {exc}')
            return 1
        validated.append((path, nb))
        print('VALIDATED structure and code syntax:', name, flush=True)
    if args.validate_only:
        print('Execution SKIPPED (--validate-only); this does not verify data, analysis, or reviewer approval.')
        return 0

    manager = kernel_manager()
    wording_pending = any('EXACT QUESTION TITLE AND INTRODUCTORY INSTRUCTIONS PENDING' in cell.source
                          for _, nb in validated for cell in nb.cells if cell.cell_type == 'markdown')
    blocked = wording_pending
    if wording_pending:
        print('BLOCKED assignment transcription: restore Project2 (1) (1).pdf and replace exact-wording placeholders.', flush=True)
    failed = False
    for path, nb in validated:
        missing = [relative for relative in nb.metadata.get('project', {}).get('required_inputs', [])
                   if not (ROOT / relative).is_file()]
        if missing:
            blocked = True
            print(f'BLOCKED inputs for {path.name}: {", ".join(missing)}', flush=True)
        if not executable_cells(nb):
            print('NOT IMPLEMENTED: no executable analysis; Markdown/TODO scaffold only:', path.name, flush=True)
            continue
        client = NotebookClient(nb, timeout=180, kernel_name='python3',
                                resources={'metadata': {'path': str(ROOT if args.cwd == 'root' else ROOT / 'notebooks')}})
        client.km = KernelManager(kernel_name='python3', kernel_spec_manager=manager)
        try:
            client.execute()
        except Exception as exc:
            failed = True
            print(f'FAIL fresh-kernel execution: {path.name}: {exc}', flush=True)
            continue
        output = '\n'.join(item.get('text', '') for cell in nb.cells if cell.cell_type == 'code'
                           for item in cell.get('outputs', []))
        if 'BLOCKED:' in output or missing:
            blocked = True
            print('BLOCKED substantive verification; available guard/setup code ran:', path.name, flush=True)
        else:
            print('EXECUTED available code in a fresh kernel:', path.name, flush=True)
        for line in output.splitlines():
            if line.startswith(('Project root:', 'BLOCKED:', 'TODO:')) or 'pending' in line.lower():
                print(' ', line, flush=True)

    print('Saved outputs, completion status, and reviewer sign-off were not changed.')
    if failed:
        return 1
    if blocked:
        print('BLOCKED: missing inputs prevent a successful data audit or completed analysis. Exit 2.')
        return 2
    print('Available executable sections passed; TODO sections remain unfinished.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
