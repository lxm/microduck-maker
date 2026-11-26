#!/usr/bin/env python3
"""Validate the archived D0.8.3 package offline, without CAD or hardware."""
import csv
import hashlib
import json
from pathlib import Path
import re
import zipfile

ROOT = Path(__file__).resolve().parents[1] / 'd0.8.3'


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def read(path):
    return json.loads(path.read_text())


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def rows(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def sexp(path):
    """Read native KiCad list structure; quoted strings retain escaped content."""
    stack, roots = [], []
    for token in re.findall(r'"(?:\\.|[^"\\])*"|[()]|[^\s()]+', path.read_text()):
        if token == '(':
            item = []
            (stack[-1] if stack else roots).append(item)
            stack.append(item)
        elif token == ')':
            require(bool(stack), f'Unbalanced native file: {path.name}')
            stack.pop()
        else:
            require(bool(stack), f'Unexpected native token: {path.name}')
            stack[-1].append(json.loads(token) if token.startswith('"') else token)
    require(not stack and len(roots) == 1, f'Incomplete native file: {path.name}')
    return roots[0]


def children(node, name):
    return [x for x in node if isinstance(x, list) and x and x[0] == name]


def child(node, name):
    found = children(node, name)
    require(len(found) == 1, f'Expected one {name}, found {len(found)}')
    return found[0]


def check_native():
    board = sexp(ROOT / 'pcb/neck_D0.kicad_pcb')
    copper = [x[1] for x in child(board, 'layers')[1:] if x[1].endswith('.Cu')]
    require(copper == ['F.Cu', 'In1.Cu', 'In2.Cu', 'B.Cu'], 'Native copper layer order changed')
    stack = child(child(board, 'setup'), 'stackup')
    weights = {x[1]: float(child(x, 'thickness')[1]) for x in children(stack, 'layer')
               if child(x, 'type')[1] == 'copper'}
    require(weights == {'F.Cu': .035, 'In1.Cu': .0175, 'In2.Cu': .0175, 'B.Cu': .035},
            'Native copper thickness changed')
    footprints = {}
    for fp in children(board, 'footprint'):
        props = {x[1]: x[2] for x in children(fp, 'property')}
        footprints[props['Reference']] = fp
    nets = {'1': '/DATA', '2': '/VBUS_SERVO', '3': '/GND'}
    for i in range(1, 7):
        ref = f'J{i}'
        fp = footprints[ref]
        props = {x[1]: x[2] for x in children(fp, 'property')}
        require(child(fp, 'layer')[1] == 'B.Cu', f'{ref} must remain on B.Cu')
        require(props['LCSC'] == ('C46061726' if i <= 4 else 'C225336'), f'{ref} part changed')
        pads = children(fp, 'pad')
        require(len(pads) == (6 if i <= 4 else 3), f'{ref} original/alternate pads changed')
        for pad in pads:
            require(child(pad, 'net')[-1] == nets[pad[1]], f'{ref}.{pad[1]} pin net changed')
            if pad[2] == 'thru_hole':
                size = list(map(float, child(pad, 'size')[1:]))
                drill = float(child(pad, 'drill')[1])
                require(size == ([1.2, 1.2] if i <= 4 else [1.6, 1.6])
                        and drill == (.7 if i <= 4 else .85), f'{ref} original pads/holes changed')
            else:
                require(i <= 4 and pad[2] == 'smd', f'{ref} unexpected pad type')
    require(child(footprints['C1'], 'layer')[1] == 'F.Cu', 'C1 must remain on F.Cu')
    c1 = children(footprints['C1'], 'pad')
    require({p[1]: child(p, 'net')[-1] for p in c1} == {'1': '/VBUS_SERVO', '2': '/GND'},
            'C1 polarity changed')
    planes = {name: {child(z, 'net')[-1] for z in children(board, 'zone')
                     if children(z, 'layer') and child(z, 'layer')[1] == name}
              for name in ['In1.Cu', 'In2.Cu']}
    require(planes == {'In1.Cu': {'/VBUS_SERVO'}, 'In2.Cu': {'/GND'}}, 'Inner plane networks changed')


def check_manufacturing():
    fabrication = ROOT / 'fabrication'
    for kind in ['single', '6up']:
        folder = fabrication / f'D0_8_3_4L_{kind}'
        zips = list(folder.glob('*.zip'))
        require(len(zips) == 1, f'{kind}: expected one Gerber ZIP')
        files = {f.name: f for f in (folder / 'gerbers').iterdir() if f.is_file()}
        with zipfile.ZipFile(zips[0]) as z:
            require(z.testzip() is None and len(z.namelist()) == 12
                    and set(z.namelist()) == set(files), f'{kind}: invalid Gerber ZIP file set')
            for name, path in files.items():
                require(z.read(name) == path.read_bytes(), f'{kind}: ZIP differs from {name}')
        job = read(next((folder / 'gerbers').glob('*.gbrjob')))
        require(job['GeneralSpecs']['LayerNumber'] == 4, f'{kind}: Gerber Job not four-layer')
        for suffix, function in [('-F_Cu.gtl', 'Copper,L1,Top'), ('-In1_Cu.g1', 'Copper,L2,Inr'),
                                 ('-In2_Cu.g2', 'Copper,L3,Inr'), ('-B_Cu.gbl', 'Copper,L4,Bot')]:
            path = next(f for n, f in files.items() if n.endswith(suffix))
            require(f'%TF.FileFunction,{function}*%' in path.read_text(), f'{kind}: {suffix} layer function')
        assembly = fabrication / 'assembly_D0_8_3_4L_20261113'
        units = 1 if kind == 'single' else 6
        for variant, per_board in [('', 7), ('_J1-J6', 6)]:
            bom = rows(assembly / kind / f'BOM{variant}.csv')
            cpl = rows(assembly / kind / f'CPL{variant}.csv')
            require(len(bom) == per_board and sum(int(r['Quantity']) for r in bom) == per_board * units,
                    f'{kind}{variant}: unexpected BOM quantities')
            expanded = {}
            for row in bom:
                refs = row['Designator'].split(',')
                require(len(refs) == int(row['Quantity']), f'{kind}: BOM ref/qty mismatch')
                for ref in refs:
                    require(ref not in expanded, f'{kind}: duplicate BOM {ref}')
                    expanded[ref] = row
            require(len(cpl) == per_board * units and len({r['Designator'] for r in cpl}) == len(cpl)
                    and set(expanded) == {r['Designator'] for r in cpl}, f'{kind}: BOM/CPL designator mismatch')
            for row in cpl:
                ref = row['Designator']
                local = ref.split('_')[-1]
                part = expanded[ref]
                if local.startswith('J'):
                    expected = 'C46061726' if int(local[1:]) <= 4 else 'C225336'
                    require(part['LCSC Part #'] == expected and row['Layer'] == 'Bottom'
                            and float(row['Rotation']) == 270, f'{kind}: {ref} part/side/angle mismatch')
                else:
                    require(local == 'C1' and not part['LCSC Part #'] and row['Layer'] == 'Top'
                            and float(row['Rotation']) == 0, f'{kind}: C1 source placeholder changed')
        archive = next(assembly.glob(f'*_{kind}_BOM_CPL_*.zip'))
        with zipfile.ZipFile(archive) as z:
            require(z.testzip() is None, f'{kind}: corrupt assembly ZIP')
            for name in z.namelist():
                if name.endswith('.csv'):
                    require(z.read(name) == (assembly / kind / name).read_bytes(), f'{kind}: assembly CSV differs: {name}')


def main():
    manifest = read(ROOT / 'manifest.json')
    require(manifest['revision'] == 'D0.8.3', 'Unexpected revision')
    actual = {str(f.relative_to(ROOT)) for f in ROOT.rglob('*') if f.is_file()
              and f.name not in {'manifest.json', '.DS_Store'} and f.suffix not in {'.kicad_prl', '.pyc', '.log'}}
    require(actual == {r['path'] for r in manifest['files']}, 'D0.8.3 archive file set changed')
    for row in manifest['files']:
        f = ROOT / row['path']
        require(sha(f) == row['sha256'] and f.stat().st_size == row['bytes'], f'Archive hash/size: {row["path"]}')
    source = read(ROOT / 'source-manifest.json')
    for row in source['source_files']:
        require(sha(ROOT / row['published_path']) == row['published_sha256'], f'Source hash: {row["published_path"]}')
        if row['published_path'].endswith('.csv') or '/gerbers/' in row['published_path'] or row['published_path'].endswith('.zip'):
            require(row['source_sha256'] == row['published_sha256'], 'Original manufacturing bytes changed')
    require(read(ROOT / 'validation/package-preservation.json')['status'] == 'PASS', 'Preservation record failed')
    expected = 'ad2daec779d53d5cdbdfa97045b463f4af4999733ee39ec2f3c62a5e174697d8'
    require(sha(ROOT / 'pcb/models3d/A2007WV_3P.step') == expected, 'Final J5/J6 model changed')
    proof = read(ROOT / 'validation/original/j5-j6-exported-3d.json')
    require(sha(ROOT / 'mechanical/MicroDuck_Neck_D0_8_3_4L_PCB_only.step') == proof['board_step_sha256'],
            'Final board STEP changed')
    for f in [*ROOT.rglob('*.kicad_pcb'), *ROOT.rglob('*.kicad_mod')]:
        text = f.read_text()
        require('Servo_Upper_Reference.step' not in text and 'Servo_Lower_Reference.step' not in text,
                f'Unbundled servo reference in {f.name}')
        project = ROOT / 'pcb' if f.suffix == '.kicad_mod' else f.parent
        for name in re.findall(r'\(model "([^"\n]+)"', text):
            require(name.startswith('${KIPRJMOD}/'), f'Nonportable model: {name}')
            path = (project / name.removeprefix('${KIPRJMOD}/')).resolve()
            require(path.is_relative_to(ROOT.resolve()) and path.is_file(), f'Missing/outside model: {name}')
    for name in ['four-layer-verification', 'single-fabrication-qa', 'panel-fabrication-qa',
                 'panel-unit-parity', 'inner-plane-Gerber-qa', 'exported-port-legends']:
        require(read(ROOT / 'validation/original' / f'{name}.json')['status'] == 'PASS', f'Original QA: {name}')
    for path in [*(ROOT / 'validation/original').glob('*drc.json'), ROOT / 'validation/packaged-drc.json']:
        d = read(path)
        require(not d['violations'] and not d['unconnected_items'] and not d.get('schematic_parity', []),
                f'DRC/parity: {path.name}')
    for path in [ROOT / 'validation/original/erc.json', ROOT / 'validation/packaged-erc.json']:
        require(not any(s['violations'] for s in read(path)['sheets']), f'ERC: {path.name}')
    check_native()
    check_manufacturing()
    print('PASS: D0.8.3 archive/source hashes, original pads, pin nets, four copper layers, portable models, ERC/DRC, Gerber and BOM/CPL')
    print('C1 exact MPN and separately recorded full-load/temperature qualification remain pending.')


if __name__ == '__main__':
    main()
