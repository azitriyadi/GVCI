# GVCI - Gest-Voice Command Interface 🖐️🎙️

> **Sistem Kendali Komputer Nirkabel Berbasis Computer Vision & Perintah Suara**
> *Diajukan sebagai Tugas Besar Mata Kuliah Network Programming (Semester Ganjil 2025/2026)*

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer_Vision-green?style=for-the-badge&logo=opencv)
![Platform](https://img.shields.io/badge/Platform-Windows-lightgrey?style=for-the-badge&logo=windows)

---

## 📖 Deskripsi Aplikasi

**GVCI (Gest-Voice Command Interface)** adalah sebuah perangkat lunak inovatif yang dirancang untuk merevolusi cara manusia berinteraksi dengan komputer. Aplikasi ini menggantikan fungsi perangkat keras konvensional (seperti *mouse* dan *keyboard*) dengan **gerakan tangan** dan **perintah suara**.

Dibangun dengan arsitektur **Client-Server** menggunakan protokol jaringan **UDP**, GVCI memungkinkan pengguna untuk mengendalikan komputer dari jarak jauh tanpa sentuhan fisik (*touchless*). Sisi *Client* bertugas menangkap gestur dan suara pengguna, kemudian mengirimkan data tersebut secara *real-time* ke sisi *Server* untuk dieksekusi menjadi gerakan kursor atau perintah sistem.

---

## 🎯 Tujuan Pengembangan

Aplikasi ini dikembangkan dengan tujuan utama untuk memberikan solusi alternatif interaksi komputer pada situasi di mana penggunaan *mouse* atau *keyboard* fisik tidak memungkinkan atau kurang efektif, antara lain:

1.  **Sektor Medis (Sterilitas):** Membantu dokter bedah melihat data pasien (MRI/Rontgen) di ruang operasi tanpa menyentuh alat, menjaga tangan tetap steril.
2.  **Lingkungan Industri:** Membahkan teknisi dengan tangan kotor (oli/kimia) untuk mengakses manual digital tanpa mengotori perangkat komputer.
3.  **Aksesibilitas (Disabilitas):** Memberikan kemandirian bagi penyandang disabilitas motorik yang kesulitan menggunakan *mouse* standar.
4.  **Presentasi Modern:** Memungkinkan pembicara mengendalikan *slide* presentasi dari jarak jauh dengan gaya futuristik.

---

## ✨ Fitur Unggulan

GVCI dilengkapi dengan serangkaian fitur cerdas yang berjalan secara simultan (*Multi-threading*):

### 1. 🖐️ Hand Gesture Navigation (Kendali Tangan)
* **Tracking Presisi:** Menggunakan algoritma MediaPipe untuk melacak 21 titik sendi tangan.
* **Gerakan Kursor:** Gerakkan jari telunjuk di udara untuk menggeser kursor *mouse* di layar target.
* **Klik Tanpa Sentuh:** Rapatkan jari telunjuk dan jari tengah (seperti mencubit) untuk melakukan "Klik Kiri".

### 2. 🎙️ Voice Command Execution (Perintah Suara)
* **Buka Aplikasi:** Cukup katakan *"Buka Google"* atau *"Buka Notepad"* untuk meluncurkan aplikasi secara instan.
* **Scroll Halaman:** Perintah *"Scroll Up"* atau *"Scroll Down"* untuk navigasi dokumen/web.
* **Force Kill App:** Fitur keamanan untuk menutup paksa aplikasi yang *hang* atau *not responding* hanya dengan suara (misal: *"Tutup Chrome"*).

### 3. ⚡ High-Performance Networking
* **Protokol UDP:** Menggunakan User Datagram Protocol untuk transmisi data super cepat dengan *latency* minimal.
* **Sistem Anti-Lag:** Mekanisme *buffer flushing* memastikan gerakan kursor tetap halus dan *real-time*.

---

## 🛠️ Teknologi yang Digunakan
Proyek ini dibangun menggunakan kombinasi teknologi berikut:
- **Bahasa Pemrograman:** Python 3.10+
- **Computer Vision:** OpenCV & MediaPipe
- **Speech Recognition:** Google Speech API
- **Automation:** PyAutoGUI & OS Module
- **Networking:** Socket Programming (UDP)

---

## 👨‍💻 Tim Pengembang

**Muhammad Azi Triyadi**
* **NPM:** 714240025

---

*© 2026 GVCI Project. Dibuat dengan semangat belajar dan inovasi.*
