# J&T Cargo – Aplikasi Optimasi Muatan

Aplikasi web Streamlit untuk implementasi **Integer Knapsack Problem (0/1)** menggunakan **Forward Recursive Dynamic Programming**.

Dataset bawaan berisi 34 barang pada **1 Juli 2025**, yang disalin dari Tabel 1 paper:

Puspitasari, L., Sugandha, A., & Nurshiami, S. R. (2025). *Implementation of Dynamic Programming Algorithm on The Integer Knapsack Problem (0/1) (Case Study: J&T Cargo Agent Purwokerto).* International Journal of Quantitative Research and Modeling, 6(3), 316–322. https://doi.org/10.46336/ijqrm.v6i3.1077

> Dataset 2 dan 3 Juli 2025 tidak disertakan sebagai data bawaan karena artikel tidak menyajikan tabel data per barang yang lengkap seperti Tabel 1 untuk 1 Juli. Aplikasi tidak membuat atau mengklaim data sintetis sebagai data asli.

## Fitur

- Dashboard ringkasan dataset dan hasil optimasi.
- Tabel dataset penelitian 1 Juli 2025.
- Optimasi dengan 0/1 Knapsack – Forward Recursive Dynamic Programming.
- Daftar barang terpilih dan tidak terpilih.
- Perbandingan hasil dengan angka yang dilaporkan paper.
- Unduh hasil keputusan dalam CSV.
- Upload CSV untuk pengujian dataset tambahan (diberi label sebagai data uji pengguna, bukan data paper).
- Cuplikan tabel perhitungan Dynamic Programming.

## Menjalankan aplikasi di komputer

1. Ekstrak ZIP ini.
2. Buka terminal pada folder `jt_cargo_streamlit`.
3. Buat virtual environment (opsional tetapi disarankan):

   ```bash
   python -m venv .venv
   ```

4. Aktifkan virtual environment:

   **Windows:**

   ```bash
   .venv\Scripts\activate
   ```

   **macOS/Linux:**

   ```bash
   source .venv/bin/activate
   ```

5. Instal dependensi:

   ```bash
   pip install -r requirements.txt
   ```

6. Jalankan aplikasi:

   ```bash
   streamlit run app.py
   ```

7. Aplikasi akan terbuka di browser. Jika tidak terbuka otomatis, salin alamat lokal yang ditampilkan terminal (biasanya `http://localhost:8501`).

## Format CSV untuk data uji tambahan

Kolom wajib:

- `no`: nomor barang unik (bilangan bulat)
- `berat`: berat barang dalam kg (bilangan bulat positif)
- `profit`: keuntungan dalam rupiah (bilangan bulat non-negatif)

Kolom opsional:

- `tujuan`: tujuan pengiriman

Template kosong tersedia sebagai `template_upload.csv`. Data yang diunggah merupakan data uji pengguna dan tidak termasuk dataset asli paper.

## Catatan metode dan validasi

- Kapasitas default mengikuti paper, yaitu 700 kg.
- Nilai optimum untuk data 1 Juli 2025 adalah keuntungan Rp3.038.850 dengan total berat 700 kg.
- Pada proses backtracking, ketika pilihan mengambil atau tidak mengambil barang menghasilkan nilai optimum yang sama, aplikasi memilih barang pada urutan yang lebih akhir. Aturan pemecah seri ini membuat daftar barang terpilih sesuai dengan daftar pada paper. Solusi optimal dapat tidak unik; yang utama adalah nilai keuntungan maksimum dan kendala kapasitas terpenuhi.
- Aplikasi ini adalah **aplikasi web Streamlit**, bukan APK Android native.

## Struktur folder

```text
jt_cargo_streamlit/
├── app.py
├── knapsack_core.py
├── requirements.txt
├── README.md
├── template_upload.csv
└── data/
    └── data_1_juli_2025.csv
```
