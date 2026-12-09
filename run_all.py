"""Bangun ulang keluaran B3 dari arsip numerik yang disertakan.

Arsip NPZ adalah keluaran eksekusi notebook komputasi penuh. Skrip ini
membaca arsip tersebut, merekonstruksi grafik/tabel ringkasan, lalu memeriksa
kelengkapan paket. Untuk menghitung ulang seluruh simulasi dari nol, jalankan
notebook melalui Jupyter sesuai README (komputasi grid halus dapat lama).
"""
from pathlib import Path
import pandas as pd
from src.analysis import load_archive, make_final_summary, verify_outputs
from src.plotting import make_figures

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
FIGURES = ROOT / "figures"


def main():
    archive_path = DATA / "hasil_T2_B3_lengkap.npz"
    print("[1/3] Memuat arsip numerik hasil simulasi...")
    archive = load_archive(archive_path)
    print("[2/3] Merekonstruksi grafik dan tabel ringkasan...")
    make_figures(archive_path, FIGURES)
    summary = make_final_summary(archive)
    summary.to_csv(DATA / "ringkasan_hasil_T2.csv", index=False)
    print("[3/3] Memeriksa seluruh keluaran utama...")
    result = verify_outputs(DATA, FIGURES)
    print(summary.to_string(index=False))
    print("Pemeriksaan otomatis:", result)
    print("Selesai. Grafik berada di figures/ dan tabel di data/.")


if __name__ == "__main__":
    main()
