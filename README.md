# TugasTPS - Battle Simulator Cannae

Simulasi pertempuran militer kuno antara Roma dan Carthage yang terinspirasi dari Pertempuran Cannae (216 SM). Project ini menggabungkan mekanik pertempuran strategis dengan sistem AI yang mengontrol gerakan dan keputusan unit di lapangan.

## Deskripsi

TugasTPS adalah aplikasi simulasi pertempuran real-time yang memungkinkan pemain mengamati dua pasukan (Roma dan Carthage) saling berhadapan dalam pertempuran yang diatur berdasarkan formasi historis. Setiap unit memiliki tipe, kemampuan, dan perilaku AI yang berbeda-beda.

Simulasi ini menampilkan elemen-elemen pertempuran militer seperti flanking, penembakan dari jarak jauh, dan sistem morale yang mempengaruhi performa unit. Hasil pertempuran ditentukan oleh strategi penempatan unit awal dan interaksi dinamis antar unit selama pertempuran berlangsung.

## Fitur Utama

### Tipe Unit
Project menggunakan tiga jenis unit dengan karakteristik unik:

- **Pemanah (Archer)**: Unit dengan jangkauan serangan jauh, cocok untuk mendukung dari belakang
- **Kavaleri (Cavalry)**: Unit bergerak cepat dengan damage tinggi, ideal untuk penyerangan flank
- **Penombak (Spearman)**: Unit dengan pertahanan kuat dan HP tinggi, berperan sebagai garis depan

### Sistem Pertempuran
Mekanik pertempuran mencakup:

- Hit chance: 80% untuk setiap serangan
- Flanking bonus: 1.25x damage ketika menyerang dari samping
- Rear attack bonus: 1.5x damage ketika menyerang dari belakang
- Damage modifier berdasarkan level morale unit penyerang

### Sistem Morale
Morale memainkan peran penting dalam simulasi. Unit akan terpengaruh oleh:

- Melihat sekutu gugur dalam radius tertentu (penalty: -2 morale per unit)
- Kehilangan 50% HP (penalty: -10 morale)
- Kehilangan 20% HP (penalty: -15 morale)
- Dikepung oleh tiga atau lebih musuh (penalty: -20 morale)

Ketika morale unit jatuh di bawah threshold (30), unit akan mengalami penalty pada performa. Jika morale mencapai nol, unit akan lari (rout) dari pertempuran.

### Formasi Historis
Kedua pasukan ditempatkan menggunakan formasi yang terinspirasi dari pertempuran historis Cannae:

**Roma (Merah)**:
- Pemanah di depan (2 baris)
- Penombak di tengah (formasi 10 unit lebar)
- Kavaleri di sayap kiri dan kanan

**Carthage (Biru)**:
- Pemanah di garis depan
- Infantry di tengah dengan formasi crescent (bulan sabit)
- Kavaleri di kedua sayap

## Persyaratan

- Python 3.7 atau lebih baru
- Pygame

## Instalasi

1. Clone repository ini atau download source code
2. Install dependency yang diperlukan:
```bash
pip install pygame
```

3. Jalankan program:
```bash
python main.py
```

## Struktur Project

```
TugasTPS/
├── main.py              Berisi game loop, setup unit, dan logika renderisasi
├── unit.py              Definisi kelas Unit dan mekanik pertempuran
├── config.py            Konfigurasi konstanta game (ukuran layar, warna, nilai gameplay)
└── unit2nm.py           Utility untuk pengelolaan data unit
```

## Cara Kerja

1. Program menginisialisasi pygame window dan menempatkan unit sesuai formasi awal
2. Setiap frame (default 5 FPS):
   - Semua unit yang masih hidup diproses dalam urutan acak
   - Setiap unit mencari musuh terdekat dan melakukan gerakan serta serangan
   - Sistem morale diupdate berdasarkan kondisi pertempuran
   - Map dirender dengan visualisasi unit dan statistik tim
3. Pertempuran berakhir ketika salah satu kondisi terpenuhi:
   - Semua unit satu tim telah dihancurkan
   - Morale rata-rata satu tim jatuh di bawah 31
   - Kedua tim saling musnah dalam kondisi yang sama

## Konfigurasi

File `config.py` mengandung semua parameter yang dapat disesuaikan:

- SCREEN_WIDTH, SCREEN_HEIGHT: Ukuran jendela aplikasi
- GRID_SIZE: Ukuran setiap cell di grid (dalam pixel)
- HIT_CHANCE: Peluang serangan mengenai target
- FLANK_BONUS, REAR_ATTACK_BONUS: Multiplier damage untuk flanking dan rear attack
- MORALE_*: Parameter yang mengontrol sistem morale
- FPS: Kecepatan simulasi

Perubahan pada nilai-nilai ini akan langsung mempengaruhi dinamika pertempuran.

## Kontrol

Program berjalan secara otomatis tanpa input pemain. Anda dapat mengamati pertempuran berlangsung dengan:

- Unit bergerak menuju musuh terdekat
- Serangan terjadi ketika musuh dalam jangkauan
- Morale berkurang atau meningkat berdasarkan situasi pertempuran
- Statistik tim ditampilkan di bagian atas layar

## Contoh Output

Saat program berjalan, Anda akan melihat:

- Grid berbasis cell dengan unit roma (merah) dan Carthage (biru)
- Setiap unit ditampilkan sebagai lingkaran dengan warna berdasarkan tipenya
- Statistik tim menunjukkan jumlah unit dan morale rata-rata
- Pesan pemenang ketika pertempuran berakhir

## Pengembangan Lebih Lanjut

Beberapa ide pengembangan:

- Tambahkan input pemain untuk mengontrol gerakan unit atau memberikan perintah
- Implementasi berbagai strategi dan formasi yang dapat dipilih
- Visualisasi yang lebih detail (animasi, efek khusus, grafik unit yang lebih baik)
- Sistem achievement atau leaderboard berdasarkan hasil pertempuran
- Mode multiplayer untuk pemain versus pemain
- Map yang lebih kompleks dengan terrain yang mempengaruhi gerakan

## Lisensi

Project ini dibuat sebagai tugas akhir dan bebas untuk digunakan dan dimodifikasi.
