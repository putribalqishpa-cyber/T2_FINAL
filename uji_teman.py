"""Dijalankan oleh mahasiswa penguji di perangkatnya sendiri: python uji_teman.py"""
import csv, platform, subprocess, sys, time
from datetime import datetime
from importlib import metadata
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SUMMARY = ROOT / "data" / "ringkasan_hasil_T2.csv"


def read_summary():
    with open(SUMMARY, newline="", encoding="utf-8") as f:
        return {r["Indikator"]: float(r["Nilai"]) for r in csv.DictReader(f)}


def version(name):
    try:
        return metadata.version(name)
    except metadata.PackageNotFoundError:
        return "tidak terpasang"


nama = input("Nama penguji: ").strip()
nim = input("NIM/kelas: ").strip()
pasang = input("Hasil 'pip install -r requirements.txt' (berhasil/gagal/tidak dijalankan): ").strip()
reference = read_summary()

lines = ["# Hasil Uji oleh Mahasiswa Lain", "",
         f"- Nama penguji: {nama}", f"- NIM/kelas: {nim}",
         f"- Waktu uji: {datetime.now():%Y-%m-%d %H:%M}",
         f"- Sistem operasi: {platform.platform()}",
         f"- Prosesor: {platform.processor() or platform.machine()}",
         f"- Python: {platform.python_version()}"]
lines += [f"- {p}: {version(p)}" for p in ("numpy", "pandas", "matplotlib")]
lines.append(f"- Instalasi dependensi (menurut penguji): {pasang}")

logs, ok = [], {}
for script in ("run_all.py", "audit_kode.py"):
    start = time.time()
    p = subprocess.run([sys.executable, script], cwd=ROOT, capture_output=True,
                       text=True, errors="replace")
    ok[script] = p.returncode == 0
    lines.append(f"- `python {script}`: {'selesai' if ok[script] else 'GAGAL'} "
                 f"(kode keluar {p.returncode}, {time.time() - start:.2f} detik)")
    logs += ["", f"## Keluaran {script}", "```", p.stdout + p.stderr, "```"]

if ok["run_all.py"]:
    new = read_summary()
    beda = [k for k, v in reference.items()
            if k not in new or abs(new[k] - v) > 1e-9 * abs(v) + 1e-18]
    lines.append(f"- Tabel ringkasan sama dengan arsip paket: {'Tidak: ' + str(beda) if beda else 'Ya'}")
    lines.append(f"- Jumlah grafik PNG: {len(list((ROOT / 'figures').glob('*.png')))}")
lines.append("- Catatan: run_all.py membangun ulang keluaran dari arsip NPZ, bukan menghitung ulang FTCS.")

out = ROOT / "HASIL_UJI_TEMAN.md"
out.write_text("\n".join(lines + logs), encoding="utf-8")
print("\n".join(lines))
print("\nTersimpan di", out.name)
