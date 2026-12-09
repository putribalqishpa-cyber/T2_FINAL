# Proyek UAS Fisika Komputasi 2 — Tema T2

**Topik:** Pelepasan obat dari matriks menggunakan persamaan difusi 1D dan skema beda hingga eksplisit (FTCS).  
**Pemilik:** Putri Balqish — 182241051.

## Pertanyaan simulasi
Berapa ketebalan lapisan matriks agar fraksi pelepasan obat memenuhi target pada waktu pengamatan yang ditentukan dari NIM?

## Persyaratan
- Python 3.11 atau lebih baru (lingkungan yang dipakai saat rekonstruksi: Python 3.13.5).
- pip.

## Instalasi dan menjalankan ulang
Buka terminal pada folder utama repositori, lalu jalankan:

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# Linux/macOS: source .venv/bin/activate
python -m pip install -r requirements.txt
python run_all.py
```

Satu perintah untuk membangun ulang grafik dan tabel ringkasan dari arsip numerik yang disertakan:

```bash
python run_all.py
```

Skrip membaca `data/hasil_T2_B3_lengkap.npz`, merekonstruksi enam grafik dan tabel ringkasan, lalu memeriksa kelengkapan berkas. Arsip NPZ dan CSV hasil simulasi penuh sudah disertakan dalam repositori. **Perlu dibedakan:** `run_all.py` merekonstruksi keluaran dari arsip hasil, bukan menghitung ulang seluruh simulasi FTCS dari kondisi awal.

Untuk menghitung ulang simulasi dari notebook (lebih berat dan dapat memerlukan waktu lebih lama), instal Jupyter dengan `python -m pip install notebook nbconvert ipykernel`, lalu jalankan dari folder utama:

```bash
jupyter nbconvert --to notebook --execute T2_Pelepasan_Obat_Pekan3_Final_Executed.ipynb --output build_notebook.ipynb
```

Notebook menyimpan hasil antara di `output_T2_B3/`. Bandingkan hasilnya dengan arsip `data/` yang disertakan.

## Parameter dan reproduksibilitas
Semua parameter utama yang diturunkan dari NIM berada di `params.py`: NIM, D, C0, waktu pengamatan, target, ketebalan awal, grid awal, dan alpha. NIM yang digunakan adalah `182241051`. Model bersifat deterministik, sehingga **seed acak tidak digunakan** (`SEED = None`).

Versi pustaka pada lingkungan yang digunakan untuk merekonstruksi grafik tercatat tepat di `requirements.txt` (NumPy 2.3.5, pandas 2.2.3, Matplotlib 3.10.8). Versi aktual pada komputer penguji dapat direkam dengan:

```bash
python --version
python -m pip freeze
```

## Struktur repositori

```text
.
├── README.md
├── requirements.txt
├── params.py
├── run_all.py
├── T2_Pelepasan_Obat_Pekan3_Final_Executed.ipynb
├── main.tex
├── src/
│   ├── solver.py
│   ├── analysis.py
│   └── plotting.py
├── data/       # NPZ dan CSV hasil eksekusi
├── figures/    # enam PNG hasil rekonstruksi dari NPZ
├── build/      # notebook hasil eksekusi (dibuat otomatis)
└── logbook.md
```

## Isi data
- `hasil_T2_B3_lengkap.npz`: arsip array numerik untuk profil, pelepasan, jangkar, konvergensi, stabilitas, dan pencarian ketebalan.
- CSV: tabel jangkar, studi ketebalan, konvergensi, bisection, stabilitas, E1/E2, dan ringkasan.
- `figures/`: enam grafik utama yang dibuat dari arsip NPZ, bukan dari variabel sesi interaktif.

## Uji otomatis
`run_all.py` memeriksa keberadaan arsip, enam CSV utama, dan enam gambar. Pemeriksaan tersebut adalah pemeriksaan kelengkapan keluaran; bukan pengganti uji independen oleh mahasiswa lain. Hasil uji mahasiswa lain dicatat pada `VERIFIKASI_MAHASISWA.md` bagian B.

## Batasan yang perlu diketahui
- Reproduksi penuh menjalankan notebook dan dapat memerlukan sumber daya/waktu yang berbeda pada setiap komputer.
- Model adalah difusi 1D dengan batas konsentrasi nol sebagaimana didefinisikan di notebook; hasil bukan validasi eksperimental pelepasan obat nyata.
- Data E1 yang bersifat historis harus dijelaskan sesuai asal pengukurannya; jangan menyatakan pengujian laptop pribadi jika memang dilakukan di Google Colab.

## Penggunaan AI
Isi pernyataan penggunaan AI di laporan sesuai bantuan yang benar-benar digunakan. Pemilik repositori tetap bertanggung jawab memahami dan memverifikasi setiap persamaan, fungsi, serta angka.

## Bukti uji reproduksibilitas
Ringkasan uji rekonstruksi di lingkungan komputasi terpisah dan batasannya dicatat di `VERIFIKASI_MAHASISWA.md`; log perintah tersedia di `bukti_verifikasi/run_all_test.log`. Uji ini bukan pengesahan mahasiswa lain dan bukan penghitungan ulang FTCS penuh. Uji oleh mahasiswa lain (EVA, 182241055/B22, Windows 11, Python 3.14.3, 8 Desember 2026) sudah dicatat pada bagian B `VERIFIKASI_MAHASISWA.md` beserta screenshot di `bukti_eksekusi_B3/`. Paraf penguji belum ada.


## Audit dan dokumen finalisasi B3
- `AUDIT.md` menjelaskan ruang lingkup audit yang sesuai dengan solver FTCS proyek ini.
- `python audit_kode.py` menjalankan pemeriksaan parameter, determinisme, neraca massa, tren ketebalan, validasi alpha, dan integritas arsip NPZ.
- `data/audit_kode.csv` berisi hasil aktual dari skrip audit.
- `data/akar_waktu.csv`, `data/galat_ketebalan.csv`, `data/stabilitas.csv`, `data/ringkasan_stabilitas.csv`, `data/metadata_reproduksibilitas.csv`, `data/benchmark_E2_B3.csv`, dan `data/hasil_ketebalan_maksimum.csv` adalah tabel tambahan yang diturunkan dari file numerik proyek yang sudah disertakan.
- `logbook_B3_Putri.pdf` adalah draf logbook. Tanggal, refleksi, dan diskusi AI harus diisi berdasarkan catatan asli.
- `bukti_eksekusi_B3/` berisi panduan dan formulir untuk mengumpulkan bukti autentik. Folder ini berisi screenshot uji asli dari penguji lain dan tidak berisi screenshot buatan.
- `Checkpoint_B3_Putri.py` adalah launcher kompatibilitas untuk `run_all.py`.

**Catatan:** audit proyek ini berbeda dari audit Monte Carlo/Lampiran 3 pada repositori Eva. Isi audit tidak disalin karena kode dan objek pengujiannya berbeda.


## Laporan teknis
- `main.tex` adalah sumber LaTeX lengkap untuk laporan teknis.
- `main.pdf` adalah hasil kompilasi dari `main.tex` (10 halaman). Kompilasi berhasil menggunakan `latexmk -pdf`.
