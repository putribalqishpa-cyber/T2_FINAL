"""Audit numerik dan integritas repositori T2 (difusi 1D, FTCS).

Audit ini menguji kode milik repositori Putri: parameter NIM, determinisme,
keseimbangan massa, respons terhadap ketebalan, batas stabilitas, dan arsip NPZ.
Ini BUKAN audit kode Monte Carlo/Lampiran 3 milik repositori pembanding Eva.
"""
from pathlib import Path
import csv
import numpy as np
from params import NIM, D, C0, T_OBS, TARGET, L_AWAL, NX_AWAL, ALPHA_TARGET
from src.solver import simulate_diffusion, release_fraction

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"


def record(rows, name, passed, measured, expected, note):
    rows.append({
        "pengujian": name,
        "status": "LULUS" if passed else "PERLU_DIPERIKSA",
        "nilai_terukur": measured,
        "kriteria": expected,
        "catatan": note,
    })


def main():
    rows = []

    # 1. Parameter NIM dan kesesuaian parameter yang tersimpan dalam NPZ.
    npz_path = DATA / "hasil_T2_B3_lengkap.npz"
    archive = np.load(npz_path)
    checks = {
        "D": (float(archive["D"]), D),
        "C0": (float(archive["C0"]), C0),
        "T_obs": (float(archive["T_obs"]), T_OBS),
        "target": (float(archive["target"]), TARGET),
        "L_awal": (float(archive["L_awal"]), L_AWAL),
        "alpha_target": (float(archive["alpha_target"]), ALPHA_TARGET),
    }
    mismatch = [k for k, (a, b) in checks.items() if not np.isclose(a, b, rtol=0, atol=1e-14)]
    record(rows, "Konsistensi parameter NPZ dan params.py", not mismatch,
           "; ".join(f"{k}={v[0]:.8g}" for k, v in checks.items()),
           "Semua parameter sama dengan params.py",
           "NIM yang diperiksa: " + NIM + (("; berbeda: " + ", ".join(mismatch)) if mismatch else ""))

    # 2. Determinisme: dua run identik untuk model tanpa bilangan acak.
    a = simulate_diffusion(L_AWAL, T_OBS, Nx=NX_AWAL, alpha_goal=ALPHA_TARGET)
    b = simulate_diffusion(L_AWAL, T_OBS, Nx=NX_AWAL, alpha_goal=ALPHA_TARGET)
    deterministic = np.array_equal(a["release_fraction"], b["release_fraction"])
    record(rows, "Reproduksibilitas deterministik", deterministic,
           f"selisih maksimum={np.max(np.abs(a['release_fraction']-b['release_fraction'])):.3e}",
           "Dua kurva identik pada konfigurasi sama",
           "Model tidak memakai bilangan acak; seed tidak diperlukan.")

    # 3. Neraca massa.
    mass_ok = a["mass_residual_relative_max"] < 1e-10
    record(rows, "Neraca massa relatif", mass_ok,
           f"{a['mass_residual_relative_max']:.12e}", "< 1e-10",
           "Dihitung dari massa terlepas + massa tersisa dibanding massa awal.")

    # 4. Pelepasan harus menurun saat ketebalan bertambah untuk parameter ini.
    thicknesses = [0.24, 0.28, 0.32]
    fractions = [release_fraction(L, T_OBS, NX_AWAL, ALPHA_TARGET)[0] for L in thicknesses]
    monotonic = all(fractions[i] > fractions[i+1] for i in range(len(fractions)-1))
    record(rows, "Tren pelepasan terhadap ketebalan", monotonic,
           "; ".join(f"L={L:.2f}: {f:.9f}" for L, f in zip(thicknesses, fractions)),
           "Fraksi pelepasan menurun ketika L bertambah",
           "Pemeriksaan tren pada tiga ketebalan yang juga tercantum di studi_ketebalan.csv.")

    # 5. Batas stabilitas yang diterapkan solver.
    rejected = False
    try:
        simulate_diffusion(L_AWAL, T_OBS, Nx=NX_AWAL, alpha_goal=0.60)
    except ValueError:
        rejected = True
    record(rows, "Penolakan alpha di atas batas FTCS", rejected,
           "alpha_goal=0.60 ditolak" if rejected else "alpha_goal=0.60 diterima",
           "Input alpha_goal > 0.5 harus ditolak",
           "Uji ini memeriksa validasi input solver; bukan simulasi tak stabil.")

    # 6. Kelengkapan arsip utama.
    required = [
        "x_profile", "profile_values", "release_times", "release_fractions",
        "anchor_times", "convergence_Nx", "stability_045", "stability_060",
        "bisection_801_history", "L_threshold_Nx801", "F_threshold_Nx801",
        "mass_residual_relative_max",
    ]
    missing = [key for key in required if key not in archive.files]
    record(rows, "Kelengkapan kunci arsip NPZ", not missing,
           f"{len(required)-len(missing)}/{len(required)} kunci tersedia",
           f"{len(required)} kunci wajib tersedia",
           "Kunci hilang: " + (", ".join(missing) if missing else "tidak ada"))

    # 7. Validitas numerik dasar: tidak ada NaN/Inf pada data utama.
    finite = all(np.isfinite(archive[k]).all() for k in
                 ["x_profile", "profile_values", "release_times", "release_fractions"])
    record(rows, "Nilai finite pada array utama", finite,
           "semua finite" if finite else "ditemukan NaN/Inf",
           "Tidak ada NaN atau Inf",
           "Pemeriksaan array profil dan kurva pelepasan.")

    DATA.mkdir(exist_ok=True)
    with (DATA / "audit_kode.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["pengujian", "status", "nilai_terukur", "kriteria", "catatan"])
        writer.writeheader()
        writer.writerows(rows)

    for row in rows:
        print(f"[{row['status']}] {row['pengujian']}: {row['nilai_terukur']}")
    print(f"\nAudit selesai: {sum(r['status']=='LULUS' for r in rows)}/{len(rows)} pengujian lulus.")
    if any(r["status"] != "LULUS" for r in rows):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
