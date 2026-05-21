# 🚀 Project: Minimalist & Disposable CV Checker

## 📌 Ringkasan Proyek

Kita akan membuat aplikasi web sederhana untuk mengecek kualitas CV secara instan. Pengguna mengunggah CV, sistem menganalisis menggunakan AI, dan memberikan masukan (feedback).
**Aturan Utama**: Aplikasi ini _disposable_ (sekali pakai) dan _stateless_. **TIDAK ADA DATABASE**. File yang diunggah tidak boleh disimpan secara permanen.

## 🛠 Teknologi yang Digunakan

- **Frontend**: Nuxt.js (ditempatkan di folder `ui/`)
- **Backend**: Python Flask (ditempatkan di folder `backend/`)
- **AI/LLM**: Hugging Face API
- **Styling**: TailwindCSS (untuk desain yang responsif di semua perangkat)

---

## 📂 Struktur Folder

```text
cv-resume-checker/
│── frontend/               # Folder untuk Frontend (Nuxt.js)
│── backend/          # Folder untuk Backend (Python Flask)
│── issue.md          # Dokumen instruksi ini
```

---

## ✅ Tugas Frontend (Nuxt.js) - Kerjakan di folder `frontend/`

**1. Setup & Layout**

- Inisialisasi proyek Nuxt.js di dalam folder `frontend/`.
- Install TailwindCSS.
- Buat desain satu kolom (centered) yang minimalis dan **wajib responsif** (bagus di HP, Tablet, maupun Laptop). Tema terang (Light Mode).
- Eksekusi UI sebagai cakupan di folder ui/\*

**2. Halaman Utama (Upload Area)**

- Buat area "Drag & Drop" untuk upload file CV.
- Hanya menerima format `.pdf` dan `.docx`.
- Berikan validasi: **Maksimal ukuran file 2MB**. Tampilkan pesan error yang jelas jika file kebesaran atau salah format.

**3. State Loading (Menunggu Hasil)**

- Ketika file sedang dikirim ke backend, sembunyikan area upload dan tampilkan indikator loading.
- Tampilkan teks dinamis seperti: _"Mengekstrak isi CV..."_, _"Menganalisis dengan AI..."_, _"Menyusun skor..."_.

**4. Tampilan Hasil (Result Dashboard)**

- Setelah backend membalas, tampilkan data berikut:
  - **Skor Kualitas CV (0-100)**: Beri warna (Merah < 60, Kuning 60-79, Hijau 80+).
  - **Ringkasan Singkat (Summary)**: 1 paragraf singkat tentang kesan keseluruhan.
  - **Kekuatan (Strengths)**: Berupa list/poin-poin.
  - **Kekurangan (Gaps)**: Berupa list/poin-poin.
  - **Saran Perbaikan (Actionable Advice)**: Berupa list/poin-poin rekomendasi yang bisa langsung diterapkan.
- Tambahkan tombol **"Periksa CV Lainnya"** untuk mereset halaman kembali ke awal (Upload Area).

---

## ✅ Tugas Backend (Python Flask) - Kerjakan di folder `backend/`

**1. Setup & Endpoint**

- Inisialisasi proyek Python Flask.
- Buat endpoint: `POST /api/analyze-cv`. Endpoint ini menerima data berupa `multipart/form-data` (file CV).

**2. Ekstraksi Teks (Pemrosesan File)**

- Baca file yang diunggah langsung di memori (gunakan `io.BytesIO`). Jangan simpan file ke hardisk (hapus segera jika terpaksa membuat temporary file).
- Gunakan library `pdfplumber` atau `PyPDF2` untuk membaca PDF, dan `python-docx` untuk file DOCX.
- Ekstrak teksnya, lalu bersihkan dari spasi kosong atau karakter aneh yang berlebihan agar rapi dan menghemat token.

**3. Integrasi LLM (Hugging Face)**

- Siapkan instruksi AI (System Prompt). Beri tahu AI untuk bertindak sebagai _Senior Recruiter_.
- Gunakan model melalui API Hugging Face (Endpoint URL: menggunakan HuggingFace Hub).
- Kirim teks CV yang sudah dibersihkan ke model tersebut.
- **Sangat Penting**: Paksa LLM untuk membalas HANYA dalam format JSON dengan struktur seperti ini:
  ```json
  {
    "score": 85,
    "summary": "CV ini memiliki struktur yang baik...",
    "strengths": ["Penggunaan action verbs", "Desain rapi"],
    "gaps": ["Kurang metrik pencapaian"],
    "advice": ["Tambahkan angka persentase pada pengalaman kerja X"]
  }
  ```

**4. Keamanan & Kebersihan (Stateless)**

- Pastikan tidak ada data yang tertinggal di memori setelah proses selesai.
- Kembalikan respons JSON tersebut ke Frontend Nuxt.js.

---

## 🚀 Langkah Eksekusi (Untuk Junior Programmer / AI Agent)

1. Baca seluruh dokumen ini agar paham tujuan aplikasi.
2. Buat folder `frontend` dan `backend` di dalam proyek ini.
3. **Mulai dari Backend**: Setup Flask, buat fungsi ekstraksi teks (PDF/DOCX), lalu sambungkan ke Hugging Face API untuk mendapatkan JSON. Uji menggunakan Postman atau cURL.
4. **Lanjut ke Frontend**: Setup Nuxt.js + Tailwind di folder `frontend`. Buat UI sesuai dengan spesifikasi (Responsif, Drag & Drop, Loading, dan Result Dashboard).
5. **Integrasi**: Sambungkan form upload di Frontend untuk melakukan POST request ke endpoint Backend. Uji coba flow secara keseluruhan.
