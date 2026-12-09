# Bukti Verifikasi Reproduksibilitas B3

## A. Hasil uji independen di lingkungan komputasi terpisah

**Status:** LULUS untuk pengujian rekonstruksi keluaran `run_all.py` pada lingkungan komputasi ini. **Belum merupakan tanda tangan atau pengesahan mahasiswa lain.** Pengujian dilakukan oleh asisten pada direktori hasil ekstraksi baru, bukan oleh teman sekelas Putri.

| Informasi | Hasil |
|---|---|
| Tanggal pengujian | 7 Desember 2026 |
| Sistem operasi | Linux (lingkungan komputasi terisolasi) |
| Python | 3.13.5 |
| NumPy | 2.3.5 |
| pandas | 2.2.3 |
| Matplotlib | 3.10.8 |
| Direktori uji | Arsip ZIP diekstrak ke direktori baru `/mnt/data/b3_independent_verification/b3work` |
| Perintah | `python run_all.py` |
| Waktu eksekusi | 3,16 detik |
| Hasil | Berhasil; tidak ada keluaran wajib yang hilang menurut pemeriksaan skrip |
| Grafik | 6 file PNG terdeteksi/dibuat ulang |
| CSV | 11 file CSV tersedia; pemeriksaan otomatis mengenali 6 CSV utama |
| Arsip numerik | `data/hasil_T2_B3_lengkap.npz` tersedia dan berhasil dibaca |

### Ringkasan keluaran numerik

- Ketebalan ambang diperhalus (Nx=801): `2.752972e-01 cm`.
- Fraksi pelepasan pada ketebalan ambang: `6.000004e-01`.
- Residu massa relatif maksimum: `1.395849e-15`.
- Pemeriksaan otomatis: `{'csv': 6, 'figures': 6, 'missing': 0}`.

Log asli uji 7 Desember tidak ada dalam paket. `bukti_verifikasi/run_all_test.log` berisi uji ulang terpisah oleh asisten AI pada 8 Desember 2026 dengan versi pustaka berbeda (tercantum di log); bukan uji mahasiswa lain.

### Batasan uji yang harus dinyatakan

1. Pengujian dilakukan dari direktori hasil ekstraksi baru, tetapi menggunakan Python dan pustaka yang sudah tersedia pada lingkungan komputasi penguji.
2. Percobaan membuat virtual environment dan memasang dependensi dari internet tidak dapat diselesaikan karena koneksi jaringan ke indeks paket tidak tersedia. Karena itu, instalasi dependensi dari nol melalui `pip install -r requirements.txt` belum terverifikasi pada uji ini. Versi pustaka yang sudah tersedia cocok dengan versi yang dicantumkan pada `requirements.txt`.
3. `python run_all.py` merekonstruksi enam grafik dan tabel ringkasan dari arsip numerik NPZ yang disertakan. Perintah ini **bukan** penghitungan ulang seluruh simulasi FTCS dari kondisi awal. Penghitungan ulang penuh dilakukan terpisah melalui notebook sebagaimana dijelaskan di README.
4. `pip check` pada lingkungan bersama melaporkan konflik dependensi yang tidak terkait langsung dengan tiga pustaka proyek: `moviepy` meminta `pillow<12.0`, sedangkan lingkungan memiliki Pillow 12.3.0. Skrip proyek tetap berhasil dijalankan.

## B. Uji oleh mahasiswa lain

**Status:** uji dilakukan oleh mahasiswa lain di laptopnya sendiri; hasil di bawah ditranskripsi dari screenshot terminal asli (`bukti_eksekusi_B3/06_uji_teman_eva_terminal.png`) yang dikeluarkan skrip `uji_teman.py`. Bagian yang tidak terlihat pada screenshot sengaja ditandai, tidak ditebak.

- Nama mahasiswa penguji: EVA
- NIM/kelas: 182241055 / B22
- Tanggal dan waktu pengujian: 8 Desember 2026, pukul 21:55
- Sistem operasi dan spesifikasi singkat: Windows 11 (10.0.26300); prosesor AMD64 Family 23 Model 104 Stepping 1, AuthenticAMD. (Tipe laptop dan RAM tidak tercatat pada keluaran skrip.)
- Versi Python: 3.14.3 (NumPy 2.4.4, pandas 3.0.2, Matplotlib 3.10.8)
- Waktu sampai pipeline selesai: `run_all.py` 12,60 detik; `audit_kode.py` 0,79 detik (kode keluar 0 untuk keduanya)
- Perintah yang dijalankan: `python uji_teman.py`, yang memanggil `python run_all.py` dan `python audit_kode.py`
- Instalasi dependensi berhasil dari awal? **Ya, menurut penguji.** Isian ini diketik sendiri oleh penguji (tertulis "BERHASIIL", salah ketik untuk "BERHASIL") dan tidak diperiksa otomatis oleh skrip.
- Apakah 6 grafik terbentuk? **Ya** (skrip menghitung 6 file PNG di `figures/`)
- Apakah tabel CSV utama terbentuk? **Ya**: `run_all.py` selesai dengan kode keluar 0 dan tabel ringkasan sama dengan arsip paket ("Ya").
- Apakah hasil utama sesuai ringkasan laporan? **Ya**: pembandingan tabel ringkasan terhadap nilai acuan paket menyatakan sama. Catatan: karena `run_all.py` membangun ulang dari arsip NPZ, kecocokan ini diharapkan; ini bukan bukti hitung ulang FTCS.
- Pesan error/perbedaan: tidak ada pada keluaran yang terlihat di screenshot.
- Apakah audit berhasil? **Ya**: `audit_kode.py` kode keluar 0 (skrip keluar dengan kode 1 jika ada pengujian gagal).
- Bukti: `bukti_eksekusi_B3/06_uji_teman_eva_terminal.png`. File lengkap `HASIL_UJI_TEMAN.md` (berisi keluaran penuh kedua skrip) ada di laptop penguji; **minta Eva mengirimkannya** dan simpan di folder `bukti_eksekusi_B3/`.
- Nama dan paraf penguji: **belum ada**; diisi sendiri oleh Eva jika dosen mensyaratkan paraf.

### Batasan uji penguji
1. Uji ini membuktikan paket berjalan di mesin dan versi pustaka berbeda (Windows, Python 3.14.3), dan keluarannya konsisten dengan arsip.
2. `run_all.py` merekonstruksi dari arsip NPZ; ini bukan penghitungan ulang FTCS dari kondisi awal.
3. Screenshot tidak menunjukkan apakah ZIP diekstrak ke folder bersih atau apakah memakai virtual environment baru; hal ini berdasarkan keterangan penguji.
