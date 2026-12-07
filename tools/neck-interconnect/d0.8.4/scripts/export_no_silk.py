"""Check and export the silk-free variant; do not refill or alter copper."""
from pathlib import Path
import hashlib
import json
import re
import subprocess
import zipfile

P=Path(__file__).resolve().parents[1]
S=P.parent/'D0_8_4-production-20261206'
CLI='/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli'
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
            if depth==2:yield text[start:i+1]
            depth-=1
def physical(text):
    out=[]
    for r in records(text):
        if r.startswith('(footprint'):
            ref=re.search(r'\(property "Reference" "([^"]+)"',r)[1]
            value=re.search(r'\(property "Value" "([^"]+)"',r)[1]
            children=[c for c in records(r) if not c.startswith('(property')
                      and not (c.startswith('(fp_') and re.search(r'\(layer "[FB]\.SilkS"\)',c))]
            out.append((ref,value,tuple(children)))
        elif r.startswith('(gr_') and re.search(r'\(layer "[FB]\.SilkS"\)',r):continue
        else:out.append(r)
    return out
boards=[P/'pcb/neck_D0.kicad_pcb']+[next((P/'fabrication'/('D0_8_4_4L_'+kind)).glob('*.kicad_pcb')) for kind in ['single','6up']]
checks=[]
for path in boards:
    rel=path.relative_to(P)
    assert physical(path.read_text())==physical((S/rel).read_text()),str(rel)
    assert not re.search(r'\(layer "[FB]\.SilkS"\)',path.read_text()),str(rel)
    report='master-drc' if rel.parts[0]=='pcb' else ('single-fab-drc' if 'single' in str(rel) else 'panel-drc')
    args=[CLI,'pcb','drc',str(path),'--format','json','--output',str(P/'validation'/(report+'.json')),'--exit-code-violations']
    if report=='master-drc':args.append('--schematic-parity')
    subprocess.run(args,check=True)
    d=json.loads((P/'validation'/(report+'.json')).read_text())
    assert not d['violations'] and not d['unconnected_items'] and not d.get('schematic_parity',[])
    checks.append({'board':str(rel),'physical_records_exactly_match_previous_production_board':True,
                   'no_front_or_back_silkscreen_records':True,'DRC_violations':0,'unconnected':0,'sha256':sha(path)})
subprocess.run([CLI,'sch','erc',str(P/'pcb/neck_D0.kicad_sch'),'--format','json','--output',str(P/'validation/erc.json'),'--exit-code-violations'],check=True)
for f in (P/'pcb/Neck.pretty').glob('*.kicad_mod'):
    assert not re.search(r'\(layer "[FB]\.SilkS"\)',f.read_text())
outputs=[]
for kind in ['single','6up']:
    D=P/'fabrication'/('D0_8_4_4L_'+kind);board=next(D.glob('*.kicad_pcb'));G=D/'gerbers';G.mkdir(exist_ok=True)
    subprocess.run([CLI,'pcb','export','gerbers',str(board),'--output',str(G),'--layers',
                    'F.Cu,In1.Cu,In2.Cu,B.Cu,F.Mask,B.Mask,Edge.Cuts','--use-drill-file-origin','--precision','6'],check=True)
    subprocess.run([CLI,'pcb','export','drill',str(board),'--output',str(G),'--format','excellon','--drill-origin','plot',
                    '--excellon-units','mm','--excellon-zeros-format','decimal','--excellon-separate-th'],check=True)
    files=sorted(G.iterdir());assert len(files)==10
    assert not any(f.suffix in ['.gto','.gbo'] for f in files)
    job=json.loads(next(G.glob('*.gbrjob')).read_text());assert job['GeneralSpecs']['LayerNumber']==4
    assert not any('Legend' in f['FileFunction'] for f in job['FilesAttributes'])
    # Copper, mask, routed outline and drilling must remain byte-identical to
    # the last production export, apart from creation-date comments.
    comparisons=[]
    for f in files:
        if f.suffix=='.gbrjob':continue
        before=S/'fabrication'/D.name/'gerbers'/f.name
        def content(path):
            return '\n'.join(line for line in path.read_text().splitlines()
                             if not line.startswith(('%TF.CreationDate,','G04 Created by KiCad','; Created by KiCad',';Created by KiCad','; DRILL file KiCad','; #@! TF.CreationDate,')))
        assert content(f)==content(before),f.name
        comparisons.append(f.name)
    zpath=D/('MicroDuck_Neck_D0.8.4_NO_SILK_4L_'+kind+'_GERBER.zip')
    with zipfile.ZipFile(zpath,'w',zipfile.ZIP_DEFLATED) as z:
        for f in files:z.write(f,f.name)
    with zipfile.ZipFile(zpath) as z:
        assert z.testzip() is None and len(z.namelist())==10
        assert all(z.read(f.name)==f.read_bytes() for f in files)
    outputs.append({'variant':kind,'zip':str(zpath.relative_to(P)),'sha256':sha(zpath),'file_count':10,
                    'copper_layers':4,'legend_files':0,'copper_mask_outline_drill_equal_to_previous_export':comparisons})
report={'status':'PASS','variant':'D0.8.4 NO SILKSCREEN','date':'2026-12-07','checks':checks,'outputs':outputs,
        'all_physical_CAD_records_preserved':True,'no_silkscreen_layers_in_manufacturing_packages':True}
(P/'validation/no-silk-verification.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({'status':'PASS','outputs':outputs},indent=2))
