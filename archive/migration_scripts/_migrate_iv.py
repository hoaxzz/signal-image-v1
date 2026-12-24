from pathlib import Path
import re
import pandas as pd
p=Path('docs/BAB_IV_HASIL_DAN_PEMBAHASAN.md')
s=p.read_text(encoding='utf-8-sig')
assert s.count('\\tag{4.')==9
def replace(a,b,t):
    global s
    i=s.index(a);j=s.index(b,i)
    s=s[:i]+t+'\n\n'+s[j:]
images=iter(range(1,22))
s=re.sub(r'figures/bab4/[^)]+\.png',lambda _:f'figures/bab4/tesis_{next(images):02}.png',s)
s=s.replace('Tabel 4.3 menggunakan','Merujuk Persamaan (2.1), Tabel 4.3 menggunakan').replace('Pada campuran EOG 0 dB yang sama','Merujuk Persamaan (2.6), pada campuran EOG 0 dB yang sama')
replace('$$','Kolom terakhir diambil','Merujuk Persamaan (2.2)–(2.5), substitusi 0,999999997 ÷ 1,000000004 × 10^(7/20) menghasilkan pengali 2,23872. Pada titik pertama, 1,0318897 + 2,23872 × 0,0250887 menghasilkan sekitar 1,08806. Perhitungan memakai 512 titik untuk menentukan daya, bukan hanya lima titik pada Tabel 4.4.')
s=s.replace('Deret pada Gambar 4.4','Sesuai Persamaan (2.7)–(2.10), setiap amplitudo float32 disimpan sebagai empat byte RGBA. Deret pada Gambar 4.4')
s=s.replace(r'$0{,}96(31{,}5)=30{,}24$; $\theta_k=k\pi(3-\sqrt5)$ radian','0,96 × 31,5 yaitu 30,24; kenaikan sudut sekitar 2,399963 radian').replace('Mulai dari X=Y=0 dan t=k','Mulai pada (0,0) dengan sisa indeks sebesar indeks masukan').replace('Bagi t dengan','Bagi sisa indeks dengan').replace('Persamaan (3.11)','Persamaan (2.14)').replace(' Notasi dalam kurung menyatakan penggabungan bit, bukan perkalian.','')
for i,ref in enumerate(['(2.11)','(2.12)','(2.13)–(2.15)','(2.16)','(2.17)–(2.20)','(2.17)–(2.20)']):
    replace('**C. Persamaan.**','**D. Substitusi.**',f'**C. Acuan.** Penempatan mengikuti Persamaan {ref}.')
    s=s.replace(f'**E. Perhitungan lima indeks.** Persamaan (4.{i+2}) diterapkan pada lima nilai awal dari Tabel 4.6.', '**E. Hasil koordinat.** Lima nilai awal diambil dari Tabel 4.6.')
    j=s.index('\n',s.index('**H. Interpretasi.**'))
    status='Lossless Murni**. Lintasan diskret tidak memerlukan koreksi.' if i<4 else 'Lossless Bersyarat**. Penentuan alamat memerlukan pembulatan, pemeriksaan okupansi dan tabel yang konsisten.'
    s=s[:j].replace('**H. Interpretasi.**','**G. Interpretasi.**')+f'\n\n**H. Pemeriksaan integritas.** Diperoleh 512 alamat unik, nol alamat di luar batas dan nol penimpaan pada kisi aktual. Status pemetaan: **{status} Pemeriksaan ini mengacu pada Persamaan (2.48)–(2.51).'+s[j:]
s=s.replace('**F. Hasil koordinat.**\n\n','').replace('**G. Visualisasi matriks.**','**F. Visualisasi matriks.**').replace('| Perhitungan | Baris','| Perhitungan substitusi | Baris')
s=s.replace('Untuk k=3, penanda','Pada dua bit terendah, indeks 0–4 berturut-turut memberi penanda (0,0), (0,1), (1,1), (1,0), dan (0,0). Untuk indeks 4, tahap kedua memakai (0,1); setelahnya semua memakai (0,0). Untuk k=3, penanda')
s=s.replace('Persamaan (4.8)','Persamaan (2.52)').replace('$H-1$','31 atau 63 piksel')
replace('$$','Tabel 4.13 membandingkan','Sebagai contoh, lompatan Raster dari indeks 31 ke 32 berpindah satu baris dan 31 kolom. Akar dari 1 + 961 menghasilkan 31,016 piksel. Sebanyak 496 langkah satu piksel dan 15 lompatan tersebut menghasilkan rerata 1,8811 piksel.')
s=s.replace('### 4.4.9 Hasil Inverse Mapping','### 4.4.9 Verifikasi jaminan lossless dan hasil pemetaan balik\n\nPembacaan mengikuti Persamaan (2.30), lalu skala dipulihkan menurut Persamaan (2.6).')
s=s.replace('**Tabel 4.14. Pembacaan ulang tanpa model, Morton**','**Tabel 4.14. Pembacaan ulang tanpa model setelah pemulihan skala**')
i=s.index('| Indeks | Sinyal awal');j=s.index('Gambar 4.13',i)
s=s[:i]+'| Pemetaan | Indeks | Sinyal awal | Rekonstruksi | Galat absolut |\n|---|---:|---:|---:|---:|\n'+''.join(f'| {name} | {idx} | −2,70220780 | −2,70220800 | 2,384 × 10⁻⁷ |\n' for name in ['Raster','Morton','Hilbert','Square Spiral','Fermat','Vogel'] for idx in [10])+'\n'+s[j:]
s=s.replace('Selain lima indeks pertama, disertakan posisi dengan galat maksimum.','Indeks 10 dipilih karena menunjukkan galat maksimum pada semua pemetaan. Lima nilai pertama pada Tabel 4.6 pulih tanpa galat setelah perkalian.')
replace('Tabel 4.15 menunjukkan','**Tabel 4.15.', 'Tabel 4.15 menunjukkan dimensi pada satu contoh dengan kisi Raster. Operasi merujuk Persamaan (2.31)–(2.38). Dimensi berturut-turut menyatakan jumlah contoh, kanal, dan posisi. Pada dua spiral kontinu, kedua sisi spasial berubah menjadi 64. Panjang temporal dan ukuran spektrum tidak berubah.')
s=re.sub(r'\$([STF])_\{?(\d+)\}?\$',lambda m:'1×'+m[2]+{'S':'×32×32','T':'×512','F':'×257'}[m[1]],s).replace(r'$B\times512$','1×512')
replace('Misalkan $t_j','Setelah GELU','Merujuk Persamaan (2.32) dan (2.33), kontribusi kelima kanal pada bobot Raster EOG seed 42 ditambahkan ke bias. Substitusi −0,090067 − 0,475512 + 0,151764 + 0,037964 − 0,018895 − 0,113560 menghasilkan sekitar −0,508307 sebelum aktivasi.')
s=s.replace('Persamaan (3.21)','Persamaan (2.42)').replace('Setiap riwayat memuat','Merujuk Persamaan (2.39)–(2.41), laju belajar awal kedua tugas adalah 0,001 ÷ 3 dan 0,0009 ÷ 4. Laju pada epoch terpilih berada pada rentang 0,000988–0,000999 untuk EOG dan 0,000897–0,000900 untuk EMG (dibulatkan). Setiap riwayat memuat').replace('Setiap tabel berikut merangkum','Metrik mengikuti Persamaan (2.43)–(2.47). Setiap tabel berikut merangkum')
s=s.replace('Untuk pengujian tambahan, seluruh 36 bobot terbaik dimuat secara ketat. Sidik data latih dan validasi serta alamat spasial diperiksa terhadap setiap berkas bobot.', 'Berkas [inferensi lokal](data_bab4/inferensi_lokal.csv) memuat 36 kombinasi bobot terpilih, masing-masing dengan sepuluh SNR pada validasi dan sepuluh pada uji. Label Vogel diseragamkan sebelum pencocokan dengan [arsip Kaggle](../bismillah-final-v7/per_snr.csv).')
assert '$' not in s
p.write_text(s,encoding='utf8')
