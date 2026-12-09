# Audit Kode dan Data — Proyek T2 B3 Putri

**Pemilik:** Putri Balqish Prita Aulia  
**NIM:** 182241051  
**Model:** Difusi satu dimensi pada slab, skema FTCS eksplisit.

## Ruang lingkup

Audit ini disusun khusus untuk kode dan data proyek ini. Isinya tidak menyalin audit Monte Carlo/Lampiran 3 pada repositori Eva karena objek kode yang diaudit berbeda. Audit memeriksa:

1. Konsistensi parameter di `params.py` dengan metadata dalam arsip NPZ.
2. Reproduksibilitas simulasi deterministik pada input yang sama.
3. Neraca massa diskrit.
4. Tren fraksi pelepasan terhadap ketebalan.
5. Penolakan input `alpha_goal` di atas batas stabilitas yang diterapkan solver.
6. Kelengkapan kunci arsip NPZ.
7. Nilai finite pada array utama.

## Cara menjalankan

Dari direktori utama repositori:

```bash
python audit_kode.py
```

Hasil pengujian disimpan di `data/audit_kode.csv`. Nilai hasil audit dibuat ulang saat skrip dijalankan; bukan angka yang diketik manual.

## Interpretasi dan batasan

- Model tidak menggunakan bilangan acak, sehingga seed tidak diperlukan.
- Uji alpha 0,60 memeriksa bahwa solver menolak input di atas batas FTCS 0,5. Ini bukan klaim bahwa solver menjalankan simulasi tak stabil.
- Uji tren ketebalan dilakukan pada tiga nilai L yang sudah ada pada `data/studi_ketebalan.csv`.
- Audit integritas NPZ memeriksa keberadaan array dan nilai finite, bukan membuktikan kebenaran fisika model.
- `python run_all.py` merekonstruksi grafik/tabel dari arsip NPZ. Penghitungan ulang dari kondisi awal dilakukan dengan mengeksekusi notebook, sesuai README.
- Audit ini tidak menggantikan pemeriksaan manual persamaan, penilaian dosen, maupun pengujian independen oleh mahasiswa lain.
