"""Parameter fisika dan numerik proyek T2 (Pelepasan Obat dari Matriks)."""

NIM = "182241051"
ABC = NIM[-3:]
a, b, c = (int(digit) for digit in ABC)
ab = int(ABC[1:])

# Parameter yang diturunkan dari NIM sesuai ketentuan tema T2.
D = 1.0e-6 * (1.0 + 0.01 * ab)       # cm^2/s
C0 = 100.0 + c                      # mg/cm^3
T_OBS = 3600.0 * (1.0 + 0.05 * (a % 9))  # s
TARGET = 0.60 + 0.01 * (b % 5)      # fraksi

# Parameter numerik studi.
L_AWAL = 0.28                       # cm
NX_AWAL = 101                       # titik grid termasuk batas
ALPHA_TARGET = 0.45                 # harus <= 0.5 untuk FTCS 1D

# Model deterministik; tidak menggunakan bilangan acak/seed.
SEED = None
