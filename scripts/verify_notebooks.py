"""Validate all notebooks and execute preparation notebooks in fresh kernels."""
from pathlib import Path
import json
import sys
import os
import nbformat
from nbclient import NotebookClient
from jupyter_client.kernelspec import KernelSpecManager

ROOT = Path(__file__).resolve().parents[1]
os.environ['IPYTHONDIR'] = str(ROOT / '.venv/ipython')
os.environ['JUPYTER_RUNTIME_DIR'] = str(ROOT / '.venv/jupyter-runtime')
os.environ['MPLCONFIGDIR'] = str(ROOT / '.venv/matplotlib')
# A project-local kernel avoids writing into the user's global Jupyter configuration.
kernel_dir = ROOT / '.venv/share/jupyter/kernels/python3'
kernel_dir.mkdir(parents=True, exist_ok=True)
(kernel_dir / 'kernel.json').write_text(json.dumps({
    'argv': [sys.executable, '-m', 'ipykernel_launcher', '-f', '{connection_file}'],
    'display_name': 'Python (project .venv)', 'language': 'python'
}), encoding='utf-8')
manager = KernelSpecManager(kernel_dirs=[str(kernel_dir.parent)])
for path in sorted((ROOT / 'notebooks').glob('*.ipynb')):
    nb = nbformat.read(path, as_version=4)
    nbformat.validate(nb)
    if path.name.startswith(('00_', '01_')):
        client = NotebookClient(nb, timeout=180, kernel_name='python3',
                                resources={'metadata': {'path': str(ROOT / 'notebooks')}})
        client.km = __import__('jupyter_client').KernelManager(kernel_name='python3', kernel_spec_manager=manager)
        client.execute()
        nbformat.write(nb, path)
        print('Executed fresh kernel:', path.name)
    else:
        assert all(not c.source.strip() or all(not line.strip() or line.lstrip().startswith('#') for line in c.source.splitlines()) for c in nb.cells if c.cell_type == 'code')
        print('Validated TODO-only outline:', path.name)
