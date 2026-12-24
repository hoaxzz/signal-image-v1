import json
import nbformat

# Load the log file
with open('kaggle_100ep_results/mini-dncnn-square-spiral-rgba-png-denoiser.log', 'r') as f:
    log_entries = json.load(f)

# Load the notebook
with open('mini_dncnn_square_spiral_denoiser.ipynb', 'r') as f:
    nb = nbformat.read(f, as_version=4)

# Parse stdout/stderr from log entries
stdout_all = ''.join(e['data'] for e in log_entries if e['stream_name'] == 'stdout')
stderr_all = ''.join(e['data'] for e in log_entries if e['stream_name'] == 'stderr')

# Build output mapping by searching for known markers
markers = {
    'cell1_start': 'Mapping Aktif:',
    'cell3_start': '[EOG - Square Spiral RGBA PNG] Shape Sinyal:',
    'cell5_start': 'Arsitektur MiniDnCNN berhasil dibuat!',
    'cell7_start': 'Dataset [EOG] dimuat dari:',
    'cell9_start': '=== Melatih MiniDnCNN [Square Spiral RGBA PNG] pada Kontaminasi [EOG]',
    'cell11_start': '=== Melatih MiniDnCNN [Square Spiral RGBA PNG] pada Kontaminasi [EMG]',
    'cell13_start': '=== RINGKASAN RATA-RATA LINTAS 10 LEVEL SNR',
}

positions = {}
for name, marker in markers.items():
    pos = stdout_all.find(marker)
    if pos >= 0:
        positions[name] = pos
        print(name + ': pos=' + str(pos))
    else:
        print(name + ': NOT FOUND')

# Find end positions
cell1_end = stdout_all.find('[EOG - Square Spiral RGBA PNG] Shape Sinyal:')
cell3_end = stdout_all.find('Arsitektur MiniDnCNN berhasil dibuat!')
cell5_end = stdout_all.find('Dataset [EOG] dimuat dari:')
cell7_end = stdout_all.find('=== Melatih MiniDnCNN [Square Spiral RGBA PNG] pada Kontaminasi [EOG]')
cell9_end = stdout_all.find('=== Melatih MiniDnCNN [Square Spiral RGBA PNG] pada Kontaminasi [EMG]')
cell11_end = stdout_all.find('=== RINGKASAN RATA-RATA LINTAS 10 LEVEL SNR')
cell13_end = len(stdout_all)

print()
print('Cell 1: ' + str(positions['cell1_start']) + ' to ' + str(cell1_end))
print('Cell 3: ' + str(positions['cell3_start']) + ' to ' + str(cell3_end))
print('Cell 5: ' + str(positions['cell5_start']) + ' to ' + str(cell5_end))
print('Cell 7: ' + str(positions['cell7_start']) + ' to ' + str(cell7_end))
print('Cell 9: ' + str(positions['cell9_start']) + ' to ' + str(cell9_end))
print('Cell 11: ' + str(positions['cell11_start']) + ' to ' + str(cell11_end))
print('Cell 13: ' + str(positions['cell13_start']) + ' to ' + str(cell13_end))

# Extract outputs
cell_outputs = {
    1: stdout_all[positions['cell1_start']:cell1_end],
    3: stdout_all[positions['cell3_start']:cell3_end],
    5: stdout_all[positions['cell5_start']:cell5_end],
    7: stdout_all[positions['cell7_start']:cell7_end],
    9: stdout_all[positions['cell9_start']:cell9_end],
    11: stdout_all[positions['cell11_start']:cell11_end],
    13: stdout_all[positions['cell13_start']:cell13_end],
}

for idx, out in cell_outputs.items():
    print()
    print('--- Cell ' + str(idx) + ' output (' + str(len(out)) + ' chars) ---')
    print(out[:200])
    print('...')
    print(out[-200:])
