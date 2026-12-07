#!/usr/bin/env python3
"""Check the published no-silkscreen PCB archive without CAD or hardware."""
import csv
import hashlib
import io
import json
from pathlib import Path
import re
import zipfile

from validate_d083 import sexp, child, children

ROOT=Path(__file__).resolve().parents[1]/'d0.8.4'
def require(ok,message):
    if not ok:raise RuntimeError(message)
def read(path):return json.loads(path.read_text())
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def rows(path):
    with path.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))

def main():
    manifest=read(ROOT/'manifest.json')
    actual={str(f.relative_to(ROOT)) for f in ROOT.rglob('*') if f.is_file()
            and f.name not in ['manifest.json','.DS_Store'] and f.suffix not in ['.pyc','.kicad_prl','.log']}
    require(actual=={r['path'] for r in manifest['files']},'D0.8.4 archive file set changed')
    for row in manifest['files']:
        f=ROOT/row['path']
        require(sha(f)==row['sha256'] and f.stat().st_size==row['bytes'],f'Archive mismatch: {row["path"]}')
    for row in read(ROOT/'source-manifest.json')['source_files']:
        require(sha(ROOT/row['published_path'])==row['published_sha256'],f'Source mismatch: {row["published_path"]}')
        if Path(row['published_path']).suffix in ['.kicad_pcb','.kicad_mod','.kicad_sch','.step','.csv','.zip']:
            require(row['source_sha256']==row['published_sha256'],f'Published engineering bytes changed: {row["published_path"]}')
    proof=read(ROOT/'validation/no-silk-verification.json')
    require(proof['status']=='PASS' and proof['all_physical_CAD_records_preserved']
            and proof['no_silkscreen_layers_in_manufacturing_packages'],'No-silkscreen proof failed')
    for row in proof['checks']:
        require(sha(ROOT/row['board'])==row['sha256'],f'Checked board changed: {row["board"]}')
    for f in [*ROOT.rglob('*.kicad_pcb'),*ROOT.rglob('*.kicad_mod')]:
        text=f.read_text()
        require(not re.search(r'\(layer "[FB]\.SilkS"\)',text),f'Silkscreen restored: {f.name}')
        project=ROOT/'pcb' if f.suffix=='.kicad_mod' else f.parent
        for name in re.findall(r'\(model "([^"\n]+)"',text):
            require(name.startswith('${KIPRJMOD}/'),f'Nonportable model: {name}')
            target=(project/name.removeprefix('${KIPRJMOD}/')).resolve()
            require(target.is_relative_to(ROOT.resolve()) and target.is_file(),f'Missing/outside model: {name}')
    b=sexp(ROOT/'pcb/neck_D0.kicad_pcb')
    copper=[x[1] for x in child(b,'layers')[1:] if x[1].endswith('.Cu')]
    require(copper==['F.Cu','In1.Cu','In2.Cu','B.Cu'],'Four-layer order changed')
    stack=child(child(b,'setup'),'stackup')
    thickness={x[1]:float(child(x,'thickness')[1]) for x in children(stack,'layer') if child(x,'type')[1]=='copper'}
    require(thickness=={'F.Cu':.035,'In1.Cu':.0175,'In2.Cu':.0175,'B.Cu':.035},'Copper weights changed')
    fps={next(x[2] for x in children(f,'property') if x[1]=='Reference'):f for f in children(b,'footprint')}
    require(set(fps)=={f'J{i}' for i in range(1,7)}|{f'H{i}' for i in range(1,5)},'Unexpected components/testpoint/capacitor')
    for ref,fp in fps.items():
        pads=children(fp,'pad')
        if ref.startswith('H'):
            require(len(pads)==1 and pads[0][2]=='np_thru_hole' and float(child(pads[0],'drill')[1])==2,'Mounting hole changed')
            continue
        require(child(fp,'layer')[1]=='B.Cu' and len(pads)==3,'Connector side or TH-only pads changed')
        require({p[1] for p in pads}=={'1','2','3'},f'{ref} pin numbers changed')
        require(all(p[2]=='thru_hole' for p in pads),f'{ref} SMT pad restored')
        for pad in pads:
            require(float(child(pad,'drill')[1])==(.7 if int(ref[1:])<=4 else .85),f'{ref} hole enlarged/changed')
            require(child(pad,'net')[-1]=={'1':'/DATA','2':'/VBUS_SERVO','3':'/GND'}[pad[1]],f'{ref} pin mapping changed')
    for name in ['master-drc','single-fab-drc','panel-drc']:
        d=read(ROOT/'validation'/(name+'.json'))
        require(not d['violations'] and not d['unconnected_items'] and not d.get('schematic_parity',[]),f'DRC/parity: {name}')
    require(not any(s['violations'] for s in read(ROOT/'validation/erc.json')['sheets']),'ERC record not clean')
    for row in proof['outputs']:
        path=ROOT/row['zip']
        require(sha(path)==row['sha256'],'Gerber ZIP differs from checked delivery')
        files={f.name:f for f in (path.parent/'gerbers').iterdir() if f.is_file()}
        with zipfile.ZipFile(path) as z:
            require(z.testzip() is None and len(z.namelist())==10 and set(z.namelist())==set(files),'Manufacturing ZIP set')
            for name,f in files.items():require(z.read(name)==f.read_bytes(),f'Gerber differs: {name}')
            require(not any(n.endswith(('.gto','.gbo')) for n in z.namelist()),'Silkscreen Gerber restored')
            job=json.loads(z.read(next(n for n in z.namelist() if n.endswith('.gbrjob'))))
            require(job['GeneralSpecs']['LayerNumber']==4 and not any('Legend' in f['FileFunction'] for f in job['FilesAttributes']),'Job layers/legend')
            require({f['FileFunction'] for f in job['FilesAttributes'] if f['FileFunction'].startswith('Copper,')}
                    =={'Copper,L1,Top','Copper,L2,Inr','Copper,L3,Inr','Copper,L4,Bot'},'Four Gerber copper functions')
    for kind,units in [('single',1),('6up',6)]:
        folder=ROOT/'fabrication/assembly_D0_8_4'/kind
        bom,cpl=rows(folder/'BOM.csv'),rows(folder/'CPL.csv')
        expanded={}
        for row in bom:
            refs=row['Designator'].split(',')
            require(len(refs)==int(row['Quantity']),f'{kind} BOM qty/ref mismatch')
            for ref in refs:
                require(ref not in expanded,f'{kind} duplicate {ref}')
                expanded[ref]=row
        require(len(bom)==6 and len(expanded)==len(cpl)==6*units and len({x['Designator'] for x in cpl})==len(cpl)
                and set(expanded)=={x['Designator'] for x in cpl},f'{kind} BOM/CPL mismatch')
        for row in cpl:
            ref=row['Designator'];local=ref.split('_')[-1]
            require(local in {f'J{i}' for i in range(1,7)},f'Nonconnector in BOM/CPL: {ref}')
            require(expanded[ref]['LCSC Part #']==('C46061726' if int(local[1:])<=4 else 'C225336'),f'Part changed: {ref}')
            require(row['Layer']=='Bottom' and float(row['Rotation'])==270,f'Side/angle changed: {ref}')
    delivery=read(ROOT/'source-delivery-check.json');archive=ROOT/delivery['archive']
    require(sha(archive)==delivery['sha256'] and delivery['status']=='PASS','Original complete archive changed')
    with zipfile.ZipFile(archive) as z:
        require(z.testzip() is None,'Complete archive CRC failure')
        prefix='MicroDuck_Neck_D0.8.4_NO_SILK/'
        for f in [*ROOT.rglob('*.kicad_pcb'),*ROOT.rglob('*.csv')]:
            require(z.read(prefix+str(f.relative_to(ROOT)))==f.read_bytes(),f'Complete archive data differs: {f.name}')
    print('PASS: D0.8.4 source hashes, no silkscreen/TP/C1/SMT alternatives, original holes, four-layer Gerbers, BOM/CPL and complete delivery')

if __name__=='__main__':main()
