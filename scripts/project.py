"""Small path and source-validation helpers; no observations are modified."""
from pathlib import Path
import hashlib
import pandas as pd

def project_root():
    here = Path.cwd().resolve()
    for candidate in (here, *here.parents):
        if (candidate / 'requirements.txt').is_file() and (candidate / 'notebooks').is_dir():
            return candidate
    raise FileNotFoundError('Start from the project root or notebooks directory.')

def validate_source(path):
    path = Path(path)
    head = path.read_bytes()[:512].lstrip().lower()
    if b'<html' in head or b'<!doctype html' in head:
        raise ValueError(f'{path.name} contains HTML, not the intended source.')
    if path.suffix.lower() == '.pdf' and not head.startswith(b'%pdf-'):
        raise ValueError(f'{path.name} is not a PDF.')
    if path.suffix.lower() == '.dta':
        with pd.io.stata.StataReader(path) as reader:
            reader.variable_labels()
    return hashlib.sha256(path.read_bytes()).hexdigest()
