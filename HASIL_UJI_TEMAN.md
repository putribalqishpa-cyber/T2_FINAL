# Hasil Uji oleh Mahasiswa Lain

- Nama penguji: EVA
- NIM/kelas: 182241055/B22
- Waktu uji: 2026-12-08 21:55
- Sistem operasi: Windows-11-10.0.26300-SP0
- Prosesor: AMD64 Family 23 Model 104 Stepping 1, AuthenticAMD
- Python: 3.14.3
- numpy: 2.4.4
- pandas: 3.0.2
- matplotlib: 3.10.8
- Instalasi dependensi (menurut penguji): BERHASIIL
- `python run_all.py`: selesai (kode keluar 0, 12.60 detik)
- `python audit_kode.py`: selesai (kode keluar 0, 0.79 detik)
- Tabel ringkasan sama dengan arsip paket: Ya
- Jumlah grafik PNG: 6
- Catatan: run_all.py membangun ulang keluaran dari arsip NPZ, bukan menghitung ulang FTCS.

## Keluaran run_all.py
```
[1/3] Memuat arsip numerik hasil simulasi...
[2/3] Merekonstruksi grafik dan tabel ringkasan...
[3/3] Memeriksa seluruh keluaran utama...
                                        Indikator        Nilai Satuan
    Fraksi pelepasan pada L awal 0,28 cm (Nx=101) 5.869112e-01 fraksi
       Ketebalan ambang lama (Nx=101, 12 iterasi) 2.736523e-01     cm
     Pelepasan ambang lama saat diuji pada Nx=801 6.034103e-01 fraksi
        Ketebalan ambang grid Nx=401 (16 iterasi) 2.750574e-01     cm
 Ketebalan ambang diperhalus (Nx=801, 16 iterasi) 2.752972e-01     cm
        Perubahan ambang antara Nx=401 dan Nx=801 2.398682e-04     cm
Fraksi pelepasan pada ketebalan ambang diperhalus 6.000004e-01 fraksi
                  Lebar interval bisection Nx=801 6.103516e-07     cm
                   Kemiringan konvergensi log-log 1.280098e+00      -
                    Residu massa relatif maksimum 1.395849e-15      -
Pemeriksaan otomatis: {'csv': 6, 'figures': 6, 'missing': 0}
Selesai. Grafik berada di figures/ dan tabel di data/.

```

## Keluaran audit_kode.py
```
[LULUS] Konsistensi parameter NPZ dan params.py: D=1.51e-06; C0=101; T_obs=3600; target=0.6; L_awal=0.28; alpha_target=0.45
[LULUS] Reproduksibilitas deterministik: selisih maksimum=0.000e+00
[LULUS] Neraca massa relatif: 1.395848530096e-15
[LULUS] Tren pelepasan terhadap ketebalan: L=0.24: 0.677496971; L=0.28: 0.586911214; L=0.32: 0.514451322
[LULUS] Penolakan alpha di atas batas FTCS: alpha_goal=0.60 ditolak
[LULUS] Kelengkapan kunci arsip NPZ: 12/12 kunci tersedia
[LULUS] Nilai finite pada array utama: semua finite

Audit selesai: 7/7 pengujian lulus.

```