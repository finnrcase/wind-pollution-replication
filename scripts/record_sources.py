"""Validate available original files and record SHA256; never replace originals."""
import json
from pathlib import Path
from datetime import datetime, timezone
from project import validate_source

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://www.openicpsr.org/openicpsr/project/114582/version/V1'
FILES = {
    'data/raw/Valuing_the_Wind_Dataset.dta': 'Valuing_the_Wind_Dataset.dta',
    'references/Valuing_the_Wind_Estimates.do': 'Valuing_the_Wind_Estimates.do',
    'references/readme.pdf': 'readme.pdf',
}
records = []
for relative, filename in FILES.items():
    url = BASE + '/download/terms?path=%2Fopenicpsr%2F114582%2Ffcr%3Aversions%2FV1%2FData_and_Code%2F' + filename + '&type=file'
    records.append(dict(path=relative, url=url))
records.append(dict(path='references/manuscript_2014.pdf', url='https://arefiles.ucdavis.edu/uploads/filer_public/2015/01/07/manuscript.pdf', download_date='2026-11-04', version='July 24, 2014 author manuscript'))
for p in ROOT.glob('Project*.pdf'):
    records.append(dict(path=p.name, url='User supplied local assignment PDF', received_date='2026-11-04'))
for record in records:
    path = ROOT / record['path']
    record['status'] = 'validated' if path.exists() else 'missing: ICPSR login required'
    if path.exists():
        record['sha256'] = validate_source(path)
        record['bytes'] = path.stat().st_size
    record['checked_at_utc'] = datetime.now(timezone.utc).isoformat()
(ROOT / 'references/source_manifest.json').write_text(json.dumps(records, indent=2), encoding='utf-8')
print('Updated references/source_manifest.json; record manual download dates in SOURCES.md.')
