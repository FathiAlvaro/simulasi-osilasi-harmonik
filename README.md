# SuspensiSim 3D

**Simulasi Osilasi Harmonik Teredam pada Suspensi Kendaraan**

Tugas Akhir Fisika Dasar

Program ini mensimulasikan gerak suspensi (massa, pegas, dan peredam) dalam 3D berdasarkan data masukan pengguna, lalu membandingkan hasilnya dengan teori.

## Anggota Kelompok 4

| No. | Nama | NIM |
|---|---|---|
| 1 | Asy Syakira Ananda Muslim | 2610933011 |
| 2 | Raisa Athira Rendra | 2610933043 |
| 3 | Muhammad Sami Yusuf | 2610932049 |
| 4 | Meiwa Silvy Joana | 2610931030 |
| 5 | Fathi Alvaro Wiraja | 2610932029 |

## Osilasi Harmonik di Sekitar Kita

- **Suspensi kendaraan:** pegas menopang bodi mobil atau motor, sedangkan peredam kejut (*shockbreaker*) menghentikan pantulan setelah melewati lubang atau polisi tidur.
- **Kasur pegas:** pegas bergetar naik-turun saat kita duduk atau melompat, lalu pelan-pelan berhenti.
- **Ayunan:** bergerak bolak-balik di sekitar titik seimbang, mirip sistem pegas-massa.

## Persamaan Gerak

```
m · x'' = −k · x − c · v
```

| Simbol | Arti | Satuan |
|---|---|---|
| m | massa | kg |
| k | konstanta pegas | N/m |
| c | koefisien redaman | N·s/m |
| x | simpangan dari posisi seimbang | m |
| v | kecepatan (x') | m/s |

- **−kx:** gaya pemulih pegas (hukum Hooke), selalu menuju posisi seimbang.
- **−cv:** gaya redaman peredam kejut, melawan arah gerak.

## Teori yang Digunakan

| Besaran | Rumus |
|---|---|
| Frekuensi sudut alami | ω₀ = √(k/m) |
| Periode tanpa redaman | T₀ = 2π/ω₀ = 2π√(m/k) |
| Frekuensi alami | f₀ = 1/T₀ |
| Rasio redaman | ζ = c / (2√(km)) |
| Periode teredam (ζ < 1) | T_d = T₀ / √(1 − ζ²) |
| Redaman kritis | c_kritis = 2√(km) |
| Energi mekanik | E = ½mv² + ½kx² |

Massa yang besar membuat periode lebih lama, sedangkan pegas yang kaku membuat periode lebih pendek.

### Empat Jenis Redaman

| Nilai ζ | Jenis | Perilaku |
|---|---|---|
| ζ = 0 | Tanpa redaman | Osilasi harmonik sederhana; amplitudo tetap, energi kekal |
| 0 < ζ < 1 | Kurang teredam | Bergoyang beberapa kali, amplitudo mengecil, lalu berhenti |
| ζ = 1 | Redaman kritis | Kembali ke posisi seimbang paling cepat tanpa memantul |
| ζ > 1 | Lewat teredam | Kembali ke posisi seimbang perlahan tanpa bergoyang |

Suspensi kendaraan umumnya dirancang kurang teredam hingga mendekati kritis agar nyaman dan tidak memantul.

## Instalasi

Membutuhkan Python 3, `matplotlib`, dan `numpy`.

```bash
python -m pip install matplotlib numpy
```

Tersedia juga versi web yang bisa dibuka di browser tanpa instalasi.

## Cara Menggunakan

1. **Jalankan:** buka `suspensi_sim_matplotlib.py` di VS Code lalu klik **Run**, atau lewat terminal:
   ```bash
   python suspensi_sim_matplotlib.py
   ```
2. **Pilih contoh:** mobil, motor, kasur pegas, atau isi sendiri.
3. **Isi data:** m, k, c, simpangan awal, kecepatan awal, dan durasi. Tekan **Enter** untuk memakai nilai bawaan. Desimal boleh ditulis dengan titik atau koma.
4. **Amati dan baca:** animasi, grafik, dan hasil di terminal.

### Contoh Bawaan

| Pilihan | Contoh | m (kg) | k (N/m) | c (N·s/m) | Simpangan awal (cm) |
|---|---|---|---|---|---|
| 1 | Mobil | 300 | 25000 | 800 | 8 |
| 2 | Motor | 100 | 12000 | 300 | 6 |
| 3 | Kasur pegas | 80 | 6000 | 40 | 10 |

Pilihan **4 (Isi sendiri)** memakai nilai mobil sebagai nilai bawaan. Kecepatan awal bawaan 0 cm/s dan durasi bawaan 10 s.

### Syarat Input

Data yang tidak valid akan ditolak.

- `m > 0` dan `k > 0`
- `c >= 0`
- durasi > 0
- simpangan awal dan kecepatan awal tidak boleh keduanya nol

## Cara Kerja Program

1. **Input data:** fungsi `baca()` meminta m, k, c, simpangan awal, kecepatan awal, dan durasi.
2. **Perhitungan teori:** program menghitung ω₀, T₀, dan ζ, lalu mencetak jenis redaman di terminal.
3. **Inti simulasi:** metode **Euler semi-implisit** dengan Δt = 0,0005 s, diulang ribuan kali:
   ```
   a = (−k·x − c·v) / m
   v = v + a·Δt
   x = x + v·Δt
   ```
4. **Tampilan:**
   - animasi 3D pegas dan balok merah (bodi), beserta nilai t, x, v, dan E
   - lingkaran putus-putus sebagai penanda posisi seimbang
   - grafik posisi terhadap waktu
   - grafik ruang fase (x terhadap v)
5. **Pengukuran periode:** program mencatat waktu saat posisi melewati titik seimbang ke arah atas. Selisih dua waktu berurutan adalah satu periode. Tersedia juga simulasi stopwatch untuk 10 osilasi.

Animasi berjalan sekitar 30 frame per detik dan tidak berulang. Pada komputer yang lambat, animasi bisa lebih lambat dari waktu nyata.

## Keluaran Terminal

- ω₀, T₀, f₀, ζ, dan jenis redaman
- periode teredam teori (jika ζ < 1)
- jumlah osilasi, periode terukur, dan selisihnya terhadap teori
- stopwatch 10 osilasi (jika osilasinya cukup)
- energi awal dan akhir

## Hasil

### Membaca Grafik (Data Mobil)

| Aspek | c = 0 (tanpa redaman) | c > 0, contoh c = 800 (kurang teredam) |
|---|---|---|
| Grafik x–t | Sinus, amplitudo tetap | Amplitudo mengecil |
| Ruang fase | Elips tertutup | Spiral ke pusat |
| Energi | Kekal | Berkurang, berubah menjadi panas |

### Nilai Teori (Data Mobil)

| Besaran | Nilai |
|---|---|
| Periode tanpa redaman T₀ | 0,688 s |
| Periode dengan c = 800 | ± 0,696 s |
| Rasio redaman ζ | 0,146 (kurang teredam) |
| Energi awal | 80 J |
| Redaman kritis | ± 5.477 N·s/m |

Periode terukur dari simulasi: **0,676 s** (selisih 1,79%).

### Percobaan

- Massa naik → periode naik.
- Konstanta pegas naik → periode turun.
- Redaman naik → osilasi lebih cepat berhenti.
- c ≈ 5.477 N·s/m → tidak memantul.

## Keterbatasan

- Model hanya memiliki satu derajat kebebasan dan tidak memperhitungkan gaya luar, misalnya permukaan jalan.
- Jika kecepatan awal 0 dan simpangan awal positif, t = 0 ikut terhitung sebagai titik lewat nol. Akibatnya, periode terukur dan hasil stopwatch 10 osilasi sedikit lebih kecil dari nilai sebenarnya (sekitar 1–2% pada contoh bawaan).

## Kesimpulan

- Gerak bodi kendaraan pada suspensi dapat dimodelkan sebagai osilasi harmonik.
- Periode tanpa redaman ditentukan oleh massa dan konstanta pegas: T = 2π√(m/k).
- Peredam kejut menentukan seberapa cepat getaran berhenti.
- Pemahaman ini dipakai untuk merancang suspensi yang nyaman dan stabil.
