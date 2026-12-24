import json
import nbformat
from nbformat.v4 import new_output
import glob

# Fix Hilbert specifically
mapping = '01_hilbert_rgba_png'
log_files = glob.glob(f'{mapping}/kaggle_100ep_results/*.log')
nb_files = glob.glob(f'{mapping}/*.ipynb')

log_file = log_files[0]
nb_file = [f for f in nb_files if '_executed' not in f][0]

with open(log_file, 'r') as f:
    log_entries = json.load(f)

stdout_all = ''.join(e['data'] for e in log_entries if e['stream_name'] == 'stdout')
stderr_all = ''.join(e['data'] for e in log_entries if e['stream_name'] == 'stderr')

print('stdout starts with:', repr(stdout_all[:150]))

# Find markers - Hilbert uses different first marker
markers = [
    ('cell1', 'Device Aktif :'),  # Hilbert starts with Device Aktif
    ('cell3', 'Shape Sinyal:'),
    ('cell5', 'Arsitektur MiniDnCNN berhasil dibuat!'),
    ('cell7', 'Dataset [EOG] dimuat dari:'),
    ('cell9', '=== Melatih MiniDnCNN'),
    ('cell11', '=== Melatih MiniDnCNN'),
    ('cell13', '=== RINGKASAN RATA-RATA LINTAS 10 LEVEL SNR'),
]

positions = {}
for name, marker in markers:
    pos = stdout_all.find(marker)
    if pos >= 0:
        positions[name] = pos
        print(f'  {name}: pos={pos}')
    else:
        print(f'  {name}: NOT FOUND')

# Special handling: cell9 is EOG, cell11 is EMG - find second occurrence for cell11
if 'cell9' in positions:
    first_train = stdout_all.find('=== Melatih MiniDnCNN')
    second_train = stdout_all.find('=== Melatih MiniDnCNN', first_train + 1)
    if second_train >= 0:
        positions['cell11'] = second_train
        print(f'  cell11 (second): pos={second_train}')

# End positions
e1 = stdout_all.find('Shape Sinyal:')
e3 = stdout_all.find('Arsitektur MiniDnCNN berhasil dibuat!')
e5 = stdout_all.find('Dataset [EOG] dimuat dari:')
e7 = stdout_all.find('=== Melatih MiniDnCNN')
e9 = stdout_all.find('=== Melatih MiniDnCNN', e7 + 1) if e7 >= 0 else -1
e11 = stdout_all.find('=== RINGKASAN RATA-RATA LINTAS 10 LEVEL SNR')
e13 = len(stdout_all)

if e9 < 0:
    e9 = e11

cell_outputs = {}
if 'cell1' in positions: cell_outputs[1] = stdout_all[positions['cell1']:e1]
if 'cell3' in positions: cell_outputs[3] = stdout_all[positions['cell3']:e3]
if 'cell5' in positions: cell_outputs[5] = stdout_all[positions['cell5']:e5]
if 'cell7' in positions: cell_outputs[7] = stdout_all[positions['cell7']:e7]
if 'cell9' in positions: cell_outputs[9] = stdout_all[positions['cell9']:e9]
if 'cell11' in positions: cell_outputs[11] = stdout_all[positions['cell11']:e11]
if 'cell13' in positions: cell_outputs[13] = stdout_all[positions['cell13']:e13]

print('\\nCell output lengths:')
for k, v in cell_outputs.items():
    print(f'  Cell {k}: {len(v)} chars')

# Load notebook
with open(nb_file, 'r') as f:
    nb = nbformat.read(f, 4)

code_cell_indices = [i for i, c in enumerate(nb.cells) if c.cell_type == 'code']
print(f'Code cell indices: {code_cell_indices}')

if len(code_cell_indices) >= 8:
    if 1 in cell_outputs and len(code_cell_indices) > 0:
        idx = code_cell_indices[0]
        nb.cells[idx].outputs = [new_output('stream', name='stdout', text=cell_outputs[1])]
        nb.cells[idx].execution_count = 1
    
    if 3 in cell_outputs and len(code_cell_indices) > 1:
        idx = code_cell_indices[1]
        nb.cells[idx].outputs = [new_output('stream', name='stdout', text=cell_outputs[3])]
        nb.cells[idx].execution_count = 2
    
    if 5 in cell_outputs and len(code_cell_indices) > 2:
        idx = code_cell_indices[2]
        nb.cells[idx].outputs = [new_output('stream', name='stdout', text=cell_outputs[5])]
        nb.cells[idx].execution_count = 3
    
    if 7 in cell_outputs and len(code_cell_indices) > 3:
        idx = code_cell_indices[3]
        nb.cells[idx].outputs = [new_output('stream', name='stdout', text=cell_outputs[7])]
        nb.cells[idx].execution_count = 4
    
    if 9 in cell_outputs and len(code_cell_indices) > 4:
        idx = code_cell_indices[4]
        nb.cells[idx].outputs = [new_output('stream', name='stdout', text=cell_outputs[9])]
        nb.cells[idx].execution_count = 5
    
    if 11 in cell_outputs and len(code_cell_indices) > 5:
        idx = code_cell_indices[5]
        nb.cells[idx].outputs = [new_output('stream', name='stdout', text=cell_outputs[11])]
        nb.cells[idx].execution_count = 6
    
    if 13 in cell_outputs and len(code_cell_indices) > 6:
        idx = code_cell_indices[6]
        outs = [new_output('stream', name='stdout', text=cell_outputs[13])]
        outs.append(new_output('stream', name='stderr', text=stderr_all))
        nb.cells[idx].outputs = outs
        nb.cells[idx].execution_count = 7
    
    if len(code_cell_indices) > 7:
        idx = code_cell_indices[7]
        nb.cells[idx].outputs = [new_output('stream', name='stderr', text=stderr_all)]
        nb.cells[idx].execution_count = 8
    
    out_file = nb_file.replace('.ipynb', '_executed.ipynb')
    with open(out_file, 'w') as f:
        nbformat.write(nb, f)
    print(f'Saved: {out_file}')

print('Done!')
