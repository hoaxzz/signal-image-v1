from pathlib import Path
import pandas as pd
import re
p=Path('docs/BAB_IV_HASIL_DAN_PEMBAHASAN.md')
s=p.read_text(encoding='utf8')
def shift(m):
    kind,i=m[1],int(m[2])
    delta=(2 if i>=15 else 0) if kind=='Tabel' else (2 if i>=14 else int(i==13))
    return f'{kind} 4.{i+delta}'
s=re.sub(r'(Tabel|Gambar) 4\.(\d+)',shift,s)
s=s.replace('### 4.4.9 Verifikasi', '''Gambar 4.13 memperlihatkan alamat yang diminta lebih dari satu kali sebelum penyelesaian tabrakan, sesuai Persamaan (2.48)–(2.50).

![Kepadatan alamat awal](figures/bab4/tesis_22.png)

**Gambar 4.13. Tabrakan sebelum koreksi pada dua resolusi.** Sel dengan lebih dari satu permintaan hanya tampak pada kisi kecil. Peta menunjukkan alamat sebelum koreksi, bukan amplitudo yang hilang.

### 4.4.9 Verifikasi''')
df=pd.read_csv('docs/data_bab4/audit_reproduksi.csv')
def fmt(v):
    if pd.isna(v):return '—'
    return str(int(v)) if int(v)==v else f'{v:.3g}'.replace('.',',')
def table(sub):
    lines=['| Pemetaan | Kisi / bentuk | N | Unik | Tabrakan awal → akhir | Di luar | MaxAE | MAE | RMSE | Jaminan | Catatan |','|---|---|---:|---:|---:|---:|---:|---:|---:|---|---|']
    for r in sub.itertuples():
        label=r.method.replace('_roundtrip','').replace('_encode_only','').replace('_',' ')
        if r.group=='V7':label='V7 '+label
        elif r.group=='src':label='Prototipe '+label
        status=r.status.split(' (')[0].replace(' pada presisi bit','*')
        note=r.note.split(';')[0] if r.group!='V7' else ('Kisi utama' if 'Utama' in r.note else 'Kontrol ukuran')
        lines.append(f'| {label} | {r.grid.replace("x","×")} | 512 | {fmt(r.unique)} | {fmt(r.collision_before)} → {fmt(r.collision_after)} | {fmt(r.oob)} | {fmt(r.maxae)} | {fmt(r.mae)} | {fmt(r.rmse)} | {status} | {note} |')
    return '\n'.join(lines)
new='''Gambar 4.15 membandingkan galat setelah pengembalian skala dengan jarak lintasan.

![Galat dan lompatan](figures/bab4/tesis_23.png)

**Gambar 4.15. Galat pemulihan skala dan lompatan spasial.** Dua panel galat sama pada semua metode, sedangkan jarak antarsampel berbeda. Perkalian kembali menghasilkan MAE 9,2423 × 10⁻⁹ untuk contoh ini.

Tabel 4.15 memakai Persamaan (2.48)–(2.52) pada deret **setelah normalisasi, sebelum pengembalian skala**. Pembacaan langsung, tanpa jaringan, dibandingkan per byte dengan deret masukan. Setiap baris mencakup seluruh 512 titik. Tidak ada pemotongan koordinat. Cakupan mencapai 100% pada kedua ukuran, tetapi proporsi sel yang ditempati hanya 50% atau 12,5%.

**Tabel 4.15. Uji alamat dan integritas nilai ternormalisasi V7 tanpa model**

'''+table(df[df.group=='V7'])+'''

Pada sisi 32, penanganan tabrakan memindahkan titik yang akan menimpa titik sebelumnya. Pada sisi 64, kedua pemetaan radial tidak memerlukan pemindahan untuk panjang ini. Status bersyarat tetap digunakan karena perubahan panjang atau ukuran dapat mengubah keunikan hasil pembulatan. Kesamaan byte pada tabel tidak mencakup pembagian dan perkalian skala pada Tabel 4.14.

### 4.4.10 Kandidat eksplorasi dan pembanding format

Merujuk Persamaan (2.21)–(2.29), Tabel 4.16 menguji 14 fungsi sirkular, dua variasi sisi, 12 transformasi umum dan dua prototipe. Nama singkat mengikuti fungsi agar dapat ditelusuri dalam [audit numerik](data_bab4/audit_reproduksi.csv). Masukan tetap 512 nilai yang sama. Tanda pisah berarti tidak tersedia atau tidak berlaku, bukan nol. Banyak alamat FFT polar dihitung atas 257 koefisien, bukan 512 titik waktu. Pada sektor, alamat adalah pusat baca. Pada transformasi tanpa satu alamat per sampel, cakupan spasial tidak dipaksakan.

**Tabel 4.16. Keterbalikan kandidat eksplorasi pada satu segmen, tanpa pelatihan**

'''+table(df[df.group!='V7'])+'''

Tanda bintang berarti tidak eksak pada presisi bit, bukan pernyataan bahwa transformasi ideal tidak memiliki invers. STFT kompleks dan Haar mendekati nilai awal dengan galat pembulatan. GASF memerlukan rentang asal dan pemulihan diagonal; galat paling besar tidak nol. Metode tanpa dekoder tidak diberi angka rekonstruksi. Tidak ada lompatan temporal yang bermakna untuk histogram atau bidang pasangan.

Untuk polar langsung, indeks berbeda meminta 200 alamat berlebih. Penulisan terakhir tidak dapat mengembalikan nilai yang tertimpa. Sebaliknya, Raster abu-abu mempunyai alamat unik tetapi memampatkan amplitudo. Merujuk Persamaan (2.26), nilai awal 0,856061 menjadi kode 162 dan kembali sekitar 0,849286, dengan galat sekitar 0,006775. PNG mempertahankan kode 162, bukan nilai sebelum kuantisasi.

Pada sisi 32 dengan pusat dan radius dihitung ulang untuk sisi itu, m3 dan m4 lama menyisakan 403 dan 500 alamat. Angka ini tidak sama dengan 389 dan 499 dalam [rekap terdahulu](data_bab4/audit_lossless_semua_mapping.csv). Parameter pembentuk rekap lama **[PERLU VERIFIKASI]**. Tabel 4.16 memakai eksekusi ulang fungsi notebook, bukan penggabungan kedua sumber. Pada sisi 64, m3 dan m4 pulih tepat untuk contoh ini. Keduanya bukan fungsi V7. GADF hanya ditemukan sebagai konsep; tidak ada hasil terpisah yang dapat dilaporkan.

'''
s=s.replace('## 4.5 Implementasi',new+'## 4.5 Implementasi')
s=s.replace('## 4.8','## 4.8')
assert s.count('**Tabel 4.16.')==1
p.write_text(s,encoding='utf8')
