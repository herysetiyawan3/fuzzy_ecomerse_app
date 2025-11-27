# Fuzzy E-commerce App

Aplikasi web berbasis Flask untuk mengevaluasi tingkat kepuasan pelanggan e-commerce menggunakan sistem inferensi fuzzy Mamdani. Pengguna menjawab enam pertanyaan interaktif, aplikasi menghitung skor numerik (0–100) dan mengelompokkan hasil ke dalam kategori *Tidak Puas*, *Cukup Puas*, atau *Puas*.

## Fitur Utama
- **Form interaktif bertahap** dengan indikator progres dan pilihan berbentuk tombol sehingga mudah digunakan di desktop maupun mobile.
- **Mesin fuzzy Mamdani** yang memodelkan enam faktor: waktu pengiriman, kualitas produk, respons CS, harga, kejelasan deskripsi, dan kesesuaian produk.
- **Visualisasi hasil** mencakup skor numerik, label kepuasan, serta rangkuman jawaban pengguna.
- **Arsitektur modular** (`fuzzy_logic/model.py` dan `fuzzy_logic/rules.py`) untuk memudahkan penambahan variabel maupun aturan baru.

## Struktur Proyek
```
fuzzy_ecommerce_app/
├─ app.py                     # Entry point Flask
├─ config.py                  # Konfigurasi dasar Flask
├─ fuzzy_logic/
│  ├─ model.py                # Variabel, membership function, simulator
│  └─ rules.py                # Definisi aturan Mamdani
├─ templates/                 # Halaman Jinja (beranda, form, hasil)
├─ static/
│  └─ css/style.css           # Styling UI modern
├─ fuzzy_ecommerce_satisfaction.ipynb  # Eksperimen/riset tambahan
└─ venv/                      # (Opsional) Virtual environment lokal
```

## Prasyarat
- Python 3.11 (disarankan menyesuaikan dengan `venv` yang ada).
- Pip terbaru (`python -m pip install --upgrade pip`).
- Sistem operasi sudah memiliki Visual C++ Build Tools (Windows) jika diperlukan oleh dependensi ilmiah.

## Instalasi & Menjalankan
1. **Aktifkan virtual environment (opsional, jika ingin menggunakan `venv/` bawaan)**  
   ```powershell
   cd "fuzzy_ecommerce_app"
   .\venv\Scripts\activate
   ```

2. **Pasang dependensi:**  
   ```powershell
   pip install flask numpy scikit-fuzzy
   ```
   Tambahkan paket lain (mis. `python-dotenv`) sesuai kebutuhan Anda.

3. **Setel kunci rahasia (opsional tapi dianjurkan):**
   ```powershell
   $env:FLASK_SECRET="ganti_dengan_kunci_rahasia"
   ```
   Lalu modifikasi `app.py` atau gunakan `.env` untuk membaca nilai tersebut.

4. **Jalankan server pengembangan:**  
   ```powershell
   python app.py
   ```

5. **Akses aplikasi** melalui browser di `http://127.0.0.1:5000`.

## Cara Kerja Logika Fuzzy
- **Variabel Input:**  
  `waktu_pengiriman (0–10)`, `kualitas_produk (1–5)`, `respon_cs (0–100)`, `harga_produk (0–10)`, `kejelasan_deskripsi (0–10)`, `kesesuaian_produk (0–10)`.
- **Variabel Output:**  
  `kepuasan (0–100)` dengan label `tidak_puas`, `cukup_puas`, `puas`.
- **Membership Function:**  
  Semua variabel menggunakan `trimf` (triangular membership function) sebagaimana didefinisikan di `fuzzy_logic/model.py`.
- **Aturan:**  
  `fuzzy_logic/rules.py` memuat aturan Mamdani yang menggabungkan faktor-faktor di atas. Anda dapat menambah/mengubah aturan dengan menambahkan objek `ctrl.Rule`.

## Kustomisasi
- **Mengubah rentang input:** sesuaikan universe di `define_fuzzy_variables()`.
- **Memodifikasi membership:** ubah parameter `fuzz.trimf` pada `define_membership_functions()`.
- **Menambah logika UI:** edit `templates/index.html` dan `static/css/style.css` (JavaScript tambahan bisa diletakkan di `static/js/`).
- **Menambah halaman:** gunakan `templates/base.html` sebagai layout dasar.

## Pengujian Manual
1. Jalankan server (`python app.py`).
2. Buka `/beranda`, klik **Mulai Evaluasi**.
3. Isi setiap pertanyaan; gunakan rentang nilai yang valid (ditampilkan pada UI).
4. Setelah semua langkah selesai tekan **Hitung Kepuasan** untuk melihat skor.
5. Klik **Hitung Lagi** pada halaman hasil untuk melakukan simulasi baru.

## Catatan
- File `fuzzy_ecommerce_satisfaction.ipynb` berisi eksperimen/anotasi tambahan (tidak digunakan langsung oleh aplikasi Flask).
- Folder `venv/` boleh diabaikan jika Anda menggunakan lingkungan virtual sendiri. Jangan lupa menambahkannya ke `.gitignore` jika repository belum mengabaikan.

Selamat bereksperimen dengan logika fuzzy! Jika Anda menemukan bug atau ingin menambahkan fitur, dokumentasikan perubahan di README ini agar tim lain mudah mengikuti.

