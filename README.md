# Sugoi AI - Anime Recommender System 🎌

Sebuah Sistem Pemberi Rekomendasi Anime berbasis web yang menggunakan pendekatan **Semantic Transformer Fusion** (Content-Based Filtering). Proyek ini dibangun menggunakan **Django** untuk antarmuka web dan **Scikit-learn/Pandas** untuk mesin pemroses AI.

Proyek ini dikembangkan sebagai pemenuhan **Tugas Besar Mata Kuliah Sistem Pemberi Rekomendasi (Semester 6)**.

## 👥 Penulis
* **Ja'far Suryadi**
* **Adam Surya Sarwono**
* **Verdi Pangestu**
* S1 Teknik Informatika - Telkom University Purwokerto

## ✨ Fitur Utama
* **Pencarian Cerdas:** Menemukan anime berdasarkan kemiripan judul, sinopsis, dan metadata.
* **Content-Based Filtering:** Merekomendasikan 5 anime yang memiliki tingkat kemiripan cerita dan *genre* paling relevan.
* **UI/UX Modern:** Dibangun menggunakan Bootstrap 5 dengan tema *Dark Mode* yang responsif.
* **Auto-Generated Placeholder:** Menggunakan API `ui-avatars` untuk menghasilkan inisial gambar anime secara dinamis demi menjaga performa *loading* halaman.

## 🗂️ Struktur Direktori Penting
```text
📦 Web_Rekomendasi_Anime
 ┣ 📂 ai_models/            # Tempat menyimpan file .pkl (Model AI)
 ┣ 📂 anime_project/        # Konfigurasi utama Django
 ┣ 📂 recommender/          # Aplikasi Django pengolah logika rekomendasi
 ┃ ┗ 📂 templates/          # File HTML (Antarmuka)
 ┣ 📜 TUBES_SPR_MODEL_FIX.ipynb # Notebook Jupyter berisi riset & ekstraksi dataset
 ┣ 📜 requirements.txt      # Daftar dependensi library Python
 ┗ 📜 manage.py             # Script eksekusi server lokal
