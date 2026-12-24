# SuspensiSim 3D 

Simulasi osilasi harmonik teredam pada sistem suspensi (massa, pegas, dan peredam), dilengkapi animasi 3D, grafik posisi terhadap waktu, dan diagram ruang fase.

Kelompok 4
- Fathi Alvaro Wiraja
- Muhammad Sami Yusuf
- Asy Syakira Ananda Muslim
- Meiwa Silvy Joana
- Raisa Athira Rendra

## Persamaan Gerak

```
m x'' = -k x - c x'
```

| Simbol | Arti | Satuan |
|---|---|---|
| m | massa | kg |
| k | konstanta pegas | N/m |
| c | koefisien redaman | N·s/m |
| x | simpangan dari titik setimbang | m |

## Instalasi

Membutuhkan Python 3, `matplotlib`, dan `numpy`.

```bash
python -m pip install matplotlib numpy
```

## Cara Menjalankan

```bash
python suspensi_sim_matplotlib.py
```

1. Pilih contoh di terminal.
2. Isi data, atau tekan **Enter** untuk memakai nilai default (dalam kurung siku). Desimal boleh ditulis dengan titik atau koma.
3. Hasil perhitungan dicetak di terminal, lalu jendela animasi terbuka.

## Contoh Bawaan

| Pilihan | Contoh | m (kg) | k (N/m) | c (N·s/m) | Simpangan awal (cm) |
|---|---|---|---|---|---|
| 1 | Mobil | 300 | 25000 | 800 | 8 |
| 2 | Motor | 100 | 12000 | 300 | 6 |
| 3 | Kasur pegas | 80 | 6000 | 40 | 10 |

Pilihan **4 (Isi sendiri)** memakai nilai mobil sebagai default, yang bisa diganti satu per satu.

Kecepatan awal default 0 cm/s dan durasi default 10 s.

### Syarat Input

- `m > 0` dan `k > 0`
- `c >= 0`
- durasi > 0
- simpangan awal dan kecepatan awal tidak boleh keduanya nol

## Teori yang Digunakan

| Besaran | Rumus |
|---|---|
| Frekuensi sudut alami | ω₀ = √(k/m) |
| Periode alami | T₀ = 2π/ω₀ |
| Frekuensi alami | f₀ = 1/T₀ |
| Rasio redaman | ζ = c / (2√(km)) |
| Periode teredam (ζ < 1) | T_d = 2π / (ω₀√(1 − ζ²)) |
| Energi mekanik | E = ½mv² + ½kx² |

| Nilai ζ | Jenis gerak |
|---|---|
| ζ = 0 | Tanpa redaman (osilasi harmonik sederhana) |
| 0 < ζ < 1 | Kurang teredam (*underdamped*) |
| ζ = 1 | Redaman kritis |
| ζ > 1 | Lewat teredam (*overdamped*) |

## Metode Numerik

Program memakai **Euler semi-implisit** dengan langkah waktu Δt = 0,0005 s:

```
a = (-k*x - c*v) / m
v = v + a*Δt
x = x + v*Δt
```

Periode terukur dihitung dari selang waktu saat posisi melewati nol dari negatif ke positif.

## Keluaran

**Terminal:**
- ω₀, T₀, f₀, ζ, dan jenis redaman
- periode teredam teori (jika ζ < 1)
- jumlah osilasi, periode terukur, dan selisihnya terhadap teori
- simulasi "stopwatch 10 osilasi" (jika osilasinya cukup)
- energi awal dan akhir

**Jendela grafik:**
- **Kiri:** animasi 3D balok dan pegas, beserta nilai t, x, v, dan E
- **Kanan atas:** grafik posisi terhadap waktu
- **Kanan bawah:** ruang fase (x terhadap v)

Animasi berjalan sekitar 30 frame per detik dan tidak berulang. Pada komputer yang lambat, animasi bisa lebih lambat dari waktu nyata.

## Keterbatasan

- Model hanya satu derajat kebebasan dan tidak memperhitungkan gaya luar, misalnya permukaan jalan.
- Jika kecepatan awal 0 dan simpangan awal positif, waktu t = 0 ikut terhitung sebagai titik lewat nol. Akibatnya periode terukur sedikit lebih kecil dari nilai sebenarnya (sekitar 1–2% pada contoh bawaan), begitu juga hasil "stopwatch 10 osilasi".
