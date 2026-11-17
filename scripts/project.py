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

def load_original_data(path=None):
    """Read unchanged original Stata observations and labels; never select a sample."""
    path = Path(path) if path is not None else project_root() / 'data/raw/Valuing_the_Wind_Dataset.dta'
    if not path.is_file():
        raise FileNotFoundError(f'Original dataset missing: {path}. See references/SOURCES.md.')
    validate_source(path)
    with pd.io.stata.StataReader(path, convert_categoricals=False) as reader:
        labels = reader.variable_labels()
        df = reader.read()
    return df, labels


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
