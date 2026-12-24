import json
import nbformat
from nbformat.v4 import new_output
import os
import glob

# All mapping folders
mappings = [
    '01_hilbert_rgba_png',
    '02_square_spiral_rgba_png',
    '03_morton_z_order_rgba_png',
    '04_raster_rgba_png',
    '05_fermat_spiral_rgba_png',
    '06_vogel_golden_spiral_rgba_png',
]

for mapping in mappings:
    print(f'\n=== Processing {mapping} ===')
    
    # Find log file
    log_files = glob.glob(f'{mapping}/kaggle_100ep_results/*.log')
    if not log_files:
        print(f'  No log file found for {mapping}')
        continue
    log_file = log_files[0]
    
    # Find notebook
    nb_files = glob.glob(f'{mapping}/*.ipynb')
    if not nb_files:
        print(f'  No notebook found for {mapping}')
        continue
    nb_file = nb_files[0]
    
    # Load log
    with open(log_file, 'r') as f:
        log_entries = json.load(f)
    
    stdout_all = ''.join(e['data'] for e in log_entries if e['stream_name'] == 'stdout')
    stderr_all = ''.join(e['data'] for e in log_entries if e['stream_name'] == 'stderr')
    
    # Find markers in stdout
    markers = [
        ('cell1', 'Mapping Aktif:'),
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
    
    # Load notebook
    with open(nb_file, 'r') as f:
        nb = nbformat.read(f, 4)
    
    # Count code cells to map indices
    code_cell_indices = [i for i, c in enumerate(nb.cells) if c.cell_type == 'code']
    print(f'  Code cell indices: {code_cell_indices}')
    
    # Inject outputs - assuming standard 8 code cells structure
    if len(code_cell_indices) >= 8:
        # Cell 1 (config)
        if 1 in cell_outputs and len(code_cell_indices) > 0:
            idx = code_cell_indices[0]
            nb.cells[idx].outputs = [new_output('stream', name='stdout', text=cell_outputs[1])]
            nb.cells[idx].execution_count = 1
        
        # Cell 3 (png codec)
        if 3 in cell_outputs and len(code_cell_indices) > 1:
            idx = code_cell_indices[1]
            nb.cells[idx].outputs = [new_output('stream', name='stdout', text=cell_outputs[3])]
            nb.cells[idx].execution_count = 2
        
        # Cell 5 (model)
        if 5 in cell_outputs and len(code_cell_indices) > 2:
            idx = code_cell_indices[2]
            nb.cells[idx].outputs = [new_output('stream', name='stdout', text=cell_outputs[5])]
            nb.cells[idx].execution_count = 3
        
        # Cell 7 (load splits)
        if 7 in cell_outputs and len(code_cell_indices) > 3:
            idx = code_cell_indices[3]
            nb.cells[idx].outputs = [new_output('stream', name='stdout', text=cell_outputs[7])]
            nb.cells[idx].execution_count = 4
        
        # Cell 9 (train EOG)
        if 9 in cell_outputs and len(code_cell_indices) > 4:
            idx = code_cell_indices[4]
            nb.cells[idx].outputs = [new_output('stream', name='stdout', text=cell_outputs[9])]
            nb.cells[idx].execution_count = 5
        
        # Cell 11 (train EMG)
        if 11 in cell_outputs and len(code_cell_indices) > 5:
            idx = code_cell_indices[5]
            nb.cells[idx].outputs = [new_output('stream', name='stdout', text=cell_outputs[11])]
            nb.cells[idx].execution_count = 6
        
        # Cell 13 (summary plots)
        if 13 in cell_outputs and len(code_cell_indices) > 6:
            idx = code_cell_indices[6]
            outs = [new_output('stream', name='stdout', text=cell_outputs[13])]
            outs.append(new_output('stream', name='stderr', text=stderr_all))
            nb.cells[idx].outputs = outs
            nb.cells[idx].execution_count = 7
        
        # Cell 15 (demo plots)
        if len(code_cell_indices) > 7:
            idx = code_cell_indices[7]
            nb.cells[idx].outputs = [new_output('stream', name='stderr', text=stderr_all)]
            nb.cells[idx].execution_count = 8
        
        # Save
        out_file = nb_file.replace('.ipynb', '_executed.ipynb')
        with open(out_file, 'w') as f:
            nbformat.write(nb, f)
        print(f'  Saved: {out_file}')
    else:
        print(f'  Unexpected number of code cells: {len(code_cell_indices)}')

print('\nDone!')
