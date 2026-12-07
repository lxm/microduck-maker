"""Freeze and check the exact no-silkscreen delivery archive."""
from pathlib import Path
import csv
import hashlib
import io
import json
import zipfile

P=Path(__file__).resolve().parents[1]
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
r=json.loads((P/'validation/no-silk-verification.json').read_text())
assert r['status']=='PASS' and r['all_physical_CAD_records_preserved']
for row in r['checks']:assert sha(P/row['board'])==row['sha256']
for row in r['outputs']:assert sha(P/row['zip'])==row['sha256']
for kind in ['single','6up']:
    folder=P/'fabrication/assembly_D0_8_4'/kind
    with (folder/'BOM.csv').open(encoding='utf-8-sig',newline='') as f:bom=list(csv.DictReader(f))
    with (folder/'CPL.csv').open(encoding='utf-8-sig',newline='') as f:cpl=list(csv.DictReader(f))
    refs=[ref for row in bom for ref in row['Designator'].split(',')]
    assert len(refs)==len(set(refs))==len(cpl)==(6 if kind=='single' else 36)
    assert set(refs)=={row['Designator'] for row in cpl}
    assert all(row['LCSC Part #'] in ['C46061726','C225336'] for row in bom)
    assert all(row['Layer']=='Bottom' for row in cpl)
files=[]
for f in sorted(P.rglob('*')):
    if not f.is_file() or f.is_symlink() or f.name in ['release-manifest.json','delivery-check.json']:continue
    rel=f.relative_to(P)
    if f.suffix in ['.log','.pyc','.kicad_prl','.bak','.lck'] or '__pycache__' in rel.parts:continue
    if len(rel.parts)==1 and f.name not in ['README.md','design.json']:continue
    files.append(f)
manifest={'variant':'D0.8.4 NO SILKSCREEN','date':'2026-12-07','front_and_back_silkscreen':False,
          'files':[{'path':str(f.relative_to(P)),'sha256':sha(f),'bytes':f.stat().st_size} for f in files]}
mf=P/'release-manifest.json';mf.write_text(json.dumps(manifest,indent=2)+'\n');files.append(mf)
out=P/'MicroDuck_Neck_D0.8.4_NO_SILK_20261207.zip'
prefix='MicroDuck_Neck_D0.8.4_NO_SILK/'
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
    for f in files:z.write(f,prefix+str(f.relative_to(P)))
with zipfile.ZipFile(out) as z:
    assert z.testzip() is None
    for f in files:assert z.read(prefix+str(f.relative_to(P)))==f.read_bytes()
    for kind in ['single','6up']:
        name=next(n for n in z.namelist() if n.endswith('_'+kind+'_GERBER.zip'))
        with zipfile.ZipFile(io.BytesIO(z.read(name))) as g:
            assert g.testzip() is None and len(g.namelist())==10
            assert not any(n.endswith(('.gto','.gbo')) for n in g.namelist())
report={'status':'PASS','archive':out.name,'sha256':sha(out),'bytes':out.stat().st_size,'files':len(files),
        'archive_bytes_match_checked_files':True,'no_legend_files_in_either_four_layer_Gerber_package':True}
(P/'delivery-check.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
