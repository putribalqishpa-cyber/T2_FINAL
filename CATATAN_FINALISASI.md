# Catatan Finalisasi Paket B3 — Putri Balqish

## Identitas dan model
- Nama: Putri Balqish Prita Aulia
- NIM: 182241051
- Tema: T2 — Pelepasan Obat dari Matriks
- Metode: difusi 1D pada slab dengan skema FTCS eksplisit
- Parameter utama: D = 1,51 × 10⁻⁶ cm²/s; C₀ = 101 mg/cm³; T = 3.600 s; target = 60%; alpha target = 0,45.

## Hasil utama dari arsip numerik
- Ketebalan ambang pada Nx=801: 0,27529724121093746 cm.
- Fraksi pelepasan pada ketebalan tersebut: 0,6000004304376821 (60,000043%).
- Lebar interval bisection Nx=801: 6,103515625 × 10⁻⁷ cm.
- Slope konvergensi log-log: 1,2800979119.
- Residu massa relatif maksimum: 1,3958485301 × 10⁻¹⁵.

## File yang ditambahkan pada finalisasi
- `AUDIT.md` dan `audit_kode.py`: audit khusus solver FTCS dan arsip data proyek ini.
- `data/audit_kode.csv`: keluaran audit yang dihasilkan oleh skrip.
- `data/akar_waktu.csv`: salinan terstruktur dari data jangkar awal yang sudah ada.
- `data/galat_ketebalan.csv`: perbandingan ambang Nx=101, 401, dan 801 dari arsip NPZ.
- `data/stabilitas.csv` dan `data/ringkasan_stabilitas.csv`: data stabilitas dan ringkasannya dari arsip/CSV proyek.
- `data/metadata_reproduksibilitas.csv`: metadata lingkungan dan parameter.
- `data/benchmark_E2_B3.csv`: salinan bernama eksplisit dari hasil E2.
- `data/hasil_ketebalan_maksimum.csv`: ringkasan hasil ambang Nx=801.
- `Checkpoint_B3_Putri.py`: launcher kompatibilitas yang memanggil `run_all.py`.
- `logbook_B3_Putri.pdf`: draf logbook berformat PDF; kolom tanggal kegiatan, refleksi pribadi, dan catatan diskusi AI yang tidak tersedia dibiarkan untuk diisi berdasarkan catatan asli.

## Status bukti yang masih harus dilengkapi pemilik
1. Screenshot eksekusi langsung pada laptop pemilik.
2. Screenshot versi Python/library dan struktur folder dari laptop pemilik.
3. ~~Uji oleh mahasiswa lain~~ **Sudah ada** (EVA, 182241055/B22, 8 Des 2026 21:55, Windows 11, Python 3.14.3; lihat `VERIFIKASI_MAHASISWA.md` bagian B dan `bukti_eksekusi_B3/06_uji_teman_eva_terminal.png`). Masih perlu: file `HASIL_UJI_TEMAN.md` dari laptop Eva dan paraf bila diminta.
4. Video demonstrasi dan URL yang benar-benar sudah diunggah.
5. Tanggal, durasi, refleksi, dan diskusi AI berdasarkan riwayat/kegiatan sebenarnya.

## Batas klaim
`run_all.py` merekonstruksi keluaran dari arsip NPZ; bukan hitung ulang penuh FTCS. Uji di lingkungan komputasi terpisah (bagian A `VERIFIKASI_MAHASISWA.md`) bukan uji teman sekelas; uji teman sekelas adalah bagian B. Jangan mengubah status bukti tersebut tanpa pengujian baru yang benar-benar dilakukan.
