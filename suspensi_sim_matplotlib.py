"""
SuspensiSim 3D (versi matplotlib) - Osilasi Harmonik Teredam pada Suspensi
Persamaan gerak: m x'' = -k x - c x'
Instalasi : python -m pip install matplotlib numpy
Jalankan  : python suspensi_sim_matplotlib.py
"""
import math
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation


def baca(teks, default):
    """Baca angka dari pengguna; Enter = pakai nilai default."""
    while True:
        s = input(f"{teks} [{default}]: ").strip().replace(",", ".")
        if s == "":
            return default
        try:
            return float(s)
        except ValueError:
            print("  Masukkan angka yang valid.")


# ---------------- 1. INPUT DATA ----------------
print("=== SuspensiSim 3D ===")
print("Contoh: 1) Mobil  2) Motor  3) Kasur pegas  4) Isi sendiri")
pilih = input("Pilih contoh [1]: ").strip() or "1"
preset = {"1": (300, 25000, 800, 8), "2": (100, 12000, 300, 6),
          "3": (80, 6000, 40, 10)}
m0, k0, c0, A0 = preset.get(pilih, (300, 25000, 800, 8))

m = baca("Massa m (kg)", m0)
k = baca("Konstanta pegas k (N/m)", k0)
c = baca("Redaman c (N.s/m), 0 = tanpa redaman", c0)
A = baca("Simpangan awal (cm)", A0) / 100
v0 = baca("Kecepatan awal (cm/s)", 0) / 100
durasi = baca("Durasi simulasi (s)", 10)

if m <= 0 or k <= 0 or c < 0 or durasi <= 0 or (A == 0 and v0 == 0):
    raise SystemExit("Data tidak valid: m, k > 0; c >= 0; A atau v0 tidak boleh nol.")

# ---------------- 2. TEORI ----------------
w0 = math.sqrt(k / m)
T0 = 2 * math.pi / w0
zeta = c / (2 * math.sqrt(k * m))
Td = 2 * math.pi / (w0 * math.sqrt(1 - zeta ** 2)) if zeta < 1 else None
if zeta == 0:
    jenis = "Tanpa redaman (OHS murni)"
elif zeta < 1:
    jenis = "Kurang teredam (underdamped)"
elif zeta == 1:
    jenis = "Redaman kritis"
else:
    jenis = "Lewat teredam (overdamped)"
print(f"\nw0 = {w0:.3f} rad/s | T0 = {T0:.3f} s | f0 = {1/T0:.3f} Hz")
print(f"zeta = {zeta:.3f} -> {jenis}")
if Td:
    print(f"Periode teredam teori = {Td:.3f} s")

# ---------------- 3. HITUNG SIMULASI ----------------
dt = 0.0005
N = int(durasi / dt)
t = np.arange(N) * dt
X = np.zeros(N)
V = np.zeros(N)
x, v = A, v0
x_lalu = -1.0 if (A >= 0 and v0 == 0) else x
waktu_nol = []
for i in range(N):
    a = (-k * x - c * v) / m
    v += a * dt          # Euler semi-implisit
    x += v * dt
    X[i], V[i] = x, v
    if x_lalu < 0 <= x:
        waktu_nol.append(t[i])
    x_lalu = x
E = 0.5 * m * V ** 2 + 0.5 * k * X ** 2

# ---------------- 4. TAMPILAN ----------------
amp = max(abs(A), abs(v0) / w0)
skala = 1.0 / amp                      # simpangan awal digambar = 1 satuan
Z_ATAS, Z_EQ, TINGGI = 3.2, 0.2, 0.8

fig = plt.figure(figsize=(12, 6))
ax3 = fig.add_subplot(1, 2, 1, projection="3d")
axx = fig.add_subplot(2, 2, 2)
axp = fig.add_subplot(2, 2, 4)
fig.suptitle("SuspensiSim 3D - Osilasi Harmonik pada Suspensi")

ax3.set_xlim(-1.5, 1.5); ax3.set_ylim(-1.5, 1.5); ax3.set_zlim(-1.4, 3.6)
ax3.set_box_aspect((1, 1, 1.6)); ax3.set_xticks([]); ax3.set_yticks([])
ax3.plot([-1.1, 1.1, 1.1, -1.1, -1.1], [-.6, -.6, .6, .6, -.6],
         [Z_ATAS] * 5, color="gray", lw=3)
th = np.linspace(0, 2 * np.pi, 60)
ax3.plot(0.75 * np.cos(th), 0.75 * np.sin(th), [Z_EQ] * 60,
         color="gray", ls="--", lw=1)
pegas_ln, = ax3.plot([], [], [], color="teal", lw=1.5)
sisi = [ax3.plot([], [], [], color="red", lw=2)[0] for _ in range(12)]
teks = ax3.text2D(0.02, 0.92, "", transform=ax3.transAxes, family="monospace")

axx.plot(t, X * 100, color="lightsteelblue", lw=1)
titik_x, = axx.plot([], [], "o", color="red")
axx.set_xlabel("t (s)"); axx.set_ylabel("x (cm)"); axx.grid(alpha=.3)
axx.set_title("Posisi terhadap waktu")

axp.plot(V * 100, X * 100, color="mistyrose", lw=1)
jejak, = axp.plot([], [], color="red", lw=1.5)
titik_p, = axp.plot([], [], "o", color="green")
axp.set_xlabel("v (cm/s)"); axp.set_ylabel("x (cm)"); axp.grid(alpha=.3)
axp.set_title("Ruang fase")

s = 0.55
sudut = [(-s, -s), (s, -s), (s, s), (-s, s)]


def gambar_balok(zc):
    z1, z2 = zc - TINGGI / 2, zc + TINGGI / 2
    garis = []
    for j in range(4):
        p, q = sudut[j], sudut[(j + 1) % 4]
        garis.append(([p[0], q[0]], [p[1], q[1]], [z1, z1]))
        garis.append(([p[0], q[0]], [p[1], q[1]], [z2, z2]))
        garis.append(([p[0], p[0]], [p[1], p[1]], [z1, z2]))
    for ln, (gx, gy, gz) in zip(sisi, garis):
        ln.set_data(gx, gy)
        ln.set_3d_properties(gz)


langkah = max(1, int(round(1 / 30 / dt)))      # ~30 frame per detik (real-time)
frames = np.arange(0, N, langkah)


def update(i):
    zc = Z_EQ + X[i] * skala
    gambar_balok(zc)
    u = np.linspace(0, 1, 280)
    a = u * 14 * 2 * np.pi
    atas = zc + TINGGI / 2
    pegas_ln.set_data(0.28 * np.cos(a), 0.28 * np.sin(a))
    pegas_ln.set_3d_properties(atas + (Z_ATAS - atas) * u)
    titik_x.set_data([t[i]], [X[i] * 100])
    j0 = max(0, i - 4000)
    jejak.set_data(V[j0:i + 1] * 100, X[j0:i + 1] * 100)
    titik_p.set_data([V[i] * 100], [X[i] * 100])
    teks.set_text(f"t = {t[i]:5.2f} s\nx = {X[i]*100:6.2f} cm\n"
                  f"v = {V[i]*100:6.2f} cm/s\nE = {E[i]:8.2f} J")
    return []


anim = FuncAnimation(fig, update, frames=frames, interval=33, repeat=False)

# ---------------- 5. HASIL (dicetak di terminal) ----------------
print("\n=== HASIL ===")
n = len(waktu_nol) - 1
print(f"Jumlah osilasi terhitung : {max(n, 0)}")
if n >= 1:
    T_ukur = (waktu_nol[-1] - waktu_nol[0]) / n
    pembanding = Td if Td else T0
    selisih = abs(T_ukur - pembanding) / pembanding * 100
    print(f"Periode terukur (rata-rata): {T_ukur:.3f} s")
    print(f"Periode teori             : {pembanding:.3f} s (selisih {selisih:.2f}%)")
if len(waktu_nol) >= 11:
    sw = waktu_nol[10] - waktu_nol[0]
    print(f"Stopwatch 10 osilasi      : {sw:.3f} s -> T = {sw/10:.3f} s")
print(f"Energi awal / akhir       : {E[0]:.3f} J / {E[-1]:.3f} J")

plt.tight_layout()
plt.show()
