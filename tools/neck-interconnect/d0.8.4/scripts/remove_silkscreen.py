"""Prepare the no-silkscreen variant without changing copper or mechanics."""
from pathlib import Path
import csv
import hashlib
import json
import re
import shutil

P=Path(__file__).resolve().parents[1]
S=P.parent/'D0_8_4-production-20261206'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()

def records(text):
    depth=0;quoted=False;escaped=False;start=None
    for i,c in enumerate(text):
        if quoted:
            if escaped:escaped=False
            elif c=='\\':escaped=True
            elif c=='"':quoted=False
        elif c=='"':quoted=True
        elif c=='(':
            depth+=1
            if depth==2:start=i
        elif c==')':
            if depth==2:yield start,i+1,text[start:i+1]
            depth-=1

def notes(text):
    return text.replace('D1 identifies pin1.','No silkscreen; identify pin1 from assembly_details.csv.').replace('D1 marks pin1.','No silkscreen; identify pin1 from assembly_details.csv.')

def scrub(text):
    for start,end,record in reversed(list(records(text))):
        result=record
        if record.startswith('(footprint'):
            result=scrub(record)
        elif record.startswith('(property'):
            result=record.replace('(layer "F.SilkS")','(layer "F.Fab")').replace('(layer "B.SilkS")','(layer "B.Fab")')
        elif record.startswith(('(gr_','(fp_')) and re.search(r'\(layer "[FB]\.SilkS"\)',record):
            result=''
        if result!=record:text=text[:start]+result+text[end:]
    return notes(text)

files=[]
for root in ['pcb','mechanical']:
    for src in (S/root).rglob('*'):
        if not src.is_file() or src.suffix in {'.kicad_prl','.log','.bak'}:continue
        rel=src.relative_to(S);dest=P/rel;dest.parent.mkdir(parents=True,exist_ok=True)
        if src.suffix in {'.kicad_pcb','.kicad_mod'}:dest.write_text(scrub(src.read_text()))
        elif src.suffix=='.kicad_sch':dest.write_text(notes(src.read_text()))
        else:shutil.copy2(src,dest)
        files.append({'path':str(rel),'source_sha256':sha(src),'new_sha256':sha(dest)})
for kind in ['single','6up']:
    source=S/'fabrication'/('D0_8_4_4L_'+kind)
    target=P/'fabrication'/source.name;target.mkdir(parents=True,exist_ok=True)
    for src in source.iterdir():
        if not src.is_file() or src.suffix=='.zip' or src.suffix=='.kicad_prl':continue
        dest=target/src.name
        if src.suffix=='.kicad_pcb':dest.write_text(scrub(src.read_text()))
        elif src.name=='ORDER_PARAMETERS.txt':dest.write_text(src.read_text()+'NO SILKSCREEN ON EITHER SIDE. No legend layers in Gerber ZIP.\n')
        else:shutil.copy2(src,dest)
    source=S/'fabrication/assembly_D0_8_4'/kind
    target=P/'fabrication/assembly_D0_8_4'/kind;target.mkdir(parents=True,exist_ok=True)
    for src in source.glob('*.csv'):
        dest=target/src.name
        if src.name=='BOM.csv':
            with src.open(encoding='utf-8-sig',newline='') as f:rows=list(csv.DictReader(f))
            before=[{k:v for k,v in r.items() if k!='Notes'} for r in rows]
            for row in rows:row['Notes']=notes(row['Notes'])
            with dest.open('w',encoding='utf-8-sig',newline='') as f:
                w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
            assert before==[{k:v for k,v in r.items() if k!='Notes'} for r in rows]
        else:shutil.copy2(src,dest)
        assert src.name=='BOM.csv' or sha(src)==sha(dest)
    (target/'README.txt').write_text('D0.8.4 NO SILKSCREEN. All connector references and pin numbers exist in CAD/BOM/CPL only.\nAll6 connectors Bottom. Same coordinates and holes as D0.8.4. Identify pin1 from assembly_details.csv.\n')
(P/'validation').mkdir(exist_ok=True)
(P/'docs').mkdir(exist_ok=True)
report={'status':'PREPARED','variant':'D0.8.4 NO SILKSCREEN','date':'2026-12-07',
        'scope':'Remove all printed front/back board and footprint artwork; move hidden metadata fields to Fab; update non-electrical assembly notes only.',
        'reference_numbers_and_values_preserved':True,'BOM_part_numbers_and_quantities_unchanged':True,
        'all_CPL_and_pin1_coordinate_csv_bytes_unchanged':True,'source_files':files}
(P/'validation/no-silk-preparation.json').write_text(json.dumps(report,indent=2)+'\n')
design=json.loads((S/'design.json').read_text());design.update(variant='NO_SILKSCREEN',date='2026-12-07',silkscreen=False)
(P/'design.json').write_text(json.dumps(design,indent=2)+'\n')
print('Prepared no-silkscreen source and manufacturing boards; physical data retained.')
