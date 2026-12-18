# Analisis Pengujian UX (`tiket-prd-only` vs `tiket-prd-ux-skill`)

> **Status Data**: Bagian kuesioner (`n = 6`: Varian A `3`, Varian B `3`) sudah terisi dari ekspor nyata Google Forms pada 18 Desember 2026 ([analisis-kuesioner.md](../03-analisis-kuesioner/analisis-kuesioner.md)). Bagian **observasi usability langsung 3 partisipan (`P1`–`P3`)** di folder `05-observasi-usability/` masih bertanda `TODO` karena sesi observasi langsung belum dilaksanakan/diunggah.

---

## 1. Tujuan dan Rencana Pengujian

- **Tujuan**: Mengevaluasi efektivitas perubahan UX pada alur pemesanan tiket pesawat (khususnya halaman **Layanan Tambahan**) dalam mengatasi masalah `M1`–`M5` untuk persona **Nara**, membandingkan versi **PRD Only** (`https://tiket-prd-only-production.up.railway.app`) vs **PRD + UX Skill** (`https://tiket-prd-ux-skill-production.up.railway.app`).
- **Metode**:
  1. **Kuesioner Terstruktur (Dalam-Subjek / *Within-Subject*)**: Varian A (`PRD Only` → `PRD+UX`) dan Varian B (`PRD+UX` → `PRD Only`), mencakup 3 tugas netral (`T1`, `T2`, `T3`), skor SEQ (`1–7`), skor SUS standar (`0–100`), preferensi, dan pertanyaan terbuka.
  2. **Observasi Usability Langsung (Worksheet 13)**: Minimal 3 partisipan (`P1`, `P2`, `P3`) dengan *think-aloud* — *status: `TODO`*.

## 2. Profil Pengguna

- **Responden Kuesioner (`n = 6`, seluruhnya menyetujui partisipasi)**:
  - **Rentang Usia**: `< 18 tahun` = `2` (`33,3%`), `18–22 tahun` = `2` (`33,3%`), `23–27 tahun` = `2` (`33,3%`).
  - **Status**: `Pekerja` = `3` (`50,0%`), `Mahasiswa` = `2` (`33,3%`), `Pelajar` = `1` (`16,7%`).
  - **Frekuensi Pesan Tiket**: `1–2 kali setahun` = `5` (`83,3%`), `Belum pernah` = `1` (`16,7%`).
  - **Perangkat Utama**: `Ponsel (Smartphone)` = `6` (`100,0%`).
- **Partisipan Observasi Langsung (`P1`–`P3`)**: `TODO` — Belum ada sesi observasi langsung yang tercatat di [05-observasi-usability/ringkasan-P1.md](../05-observasi-usability/ringkasan-P1.md)–`P3.md`.

## 3. Hasil per Tugas (`T1`, `T2`, `T3`) — Dari Kuesioner (`n = 6`)

| Tugas | Metrik | PRD Only (`n = 6`) | PRD + UX Skill (`n = 6`) | Catatan Observasi (`P1`–`P3`) |
| --- | --- | --- | --- | --- |
| `T1` (Tanpa layanan tambahan) | Success Rate / SEQ | `100,0%` (`6` mudah) · SEQ **`5,67`** (`SD 2,16`) | `100,0%` (`6` mudah) · SEQ **`6,67`** (`SD 0,82`) | `TODO` (observasi `P1`–`P3` belum diisi) |
| `T2` (Asuransi Keterlambatan + sebut total) | Success Rate / SEQ / Akurasi total | `100,0%` (`4` mudah, `2` sulit) · SEQ **`6,00`** (`SD 1,67`) · `4/6` tepat `Rp2.333.208` | `100,0%` (`5` mudah, `1` sulit) · SEQ **`6,67`** (`SD 0,82`) · `5/6` tepat `Rp2.333.208` | `TODO` (observasi `P1`–`P3` belum diisi) |
| `T3` (Ubah keputusan layanan di bayar + total baru) | Success Rate / SEQ / Akurasi total | `100,0%` (`6` mudah) · SEQ **`5,33`** (`SD 2,58`) · `1/6` tepat `Rp2.083.208` | `100,0%` (`6` mudah) · SEQ **`6,50`** (`SD 1,22`) · `4/6` masih menulis `Rp2.333.208` | `TODO` (observasi `P1`–`P3` belum diisi) |

## 4. Daftar Masalah Usability (Berdasarkan Bukti Kuesioner `n = 6`)

Skala keparahan Nielsen (`0` = bukan masalah, `1` = kosmetik, `2` = minor, `3` = mayor, `4` = katastropik). *(Observasi `P1`–`P3` akan melengkapi daftar ini setelah sesi tatap muka berlangsung.)*

| ID | Deskripsi Masalah | Bukti Nyata (Kuesioner `n = 6`) | Keparahan (0–4) | Frekuensi | Kaitan `UX-*` & `M*` |
| --- | --- | --- | :---: | --- | --- |
| `U-01` | Alur pengubahan layanan tambahan di halaman pembayaran (`T3`) belum memicu perubahan total yang disadari sebagian responden | Hanya `1/6` responden yang melaporkan nominal baru berbeda (`Rp2.083.208` di `PRD Only`), sedangkan `4/6` menulis nominal tetap `Rp2.333.208`; saran responden: `"kurang lebih bagian pembayaran"`, `"pada bagian pembayaran"`. | `2` (Minor) | `4/6` entri nominal `T3` | `UX-04`, `UX-09`, `M2` |
| `U-02` | Kesulitan menyelesaikan tugas Asuransi Keterlambatan (`T2`) lebih sering terjadi pada `PRD Only` | `2/6` responden menjawab `"Ya, dengan kesulitan"` di `PRD Only` (`1` menulis `"tidak selesai"`, `1` menulis `"4"` alih-alih nominal Rupiah), dibandingkan `1/6` kesulitan di `PRD+UX Skill` (`5/6` tepat menyebut `Rp2.333.208`). | `2` (Minor) | `2/6` (`PRD Only`), `1/6` (`PRD+UX`) | `UX-01`, `UX-02`, `M1`, `M2` |
| `U-03` | Ketidakpahaman istilah/tampilan langkah awal menyebabkan skor SEQ lebih rendah di `PRD Only` | SEQ rata-rata `T1`–`T3` lebih rendah pada `PRD Only` (`5,67 / 6,00 / 5,33`) dibandingkan `PRD+UX Skill` (`6,67 / 6,67 / 6,50`); kutipan saran: `"buat agar mudah di pahami oleh pengguna"`. | `1` (Kosmetik) | `2/6` kutipan pemahaman | `UX-06`, `UX-07`, `M5` |

## 5. Rekomendasi Perbaikan Berprioritas

| Prioritas | Masalah Terkait | Rekomendasi Perbaikan | Dampak yang Diharapkan |
| --- | --- | --- | --- |
| Tinggi | `U-01` | Perjelas umpan balik visual di `P9 Pembayaran` setelah pengguna kembali dari `Ubah layanan tambahan` (mis. sorot selisih harga lama vs harga baru secara ringkas sebelum tombol `Bayar`). | Mencegah pengguna melewatkan pembaruan total saat mengubah layanan tambahan (`T3`). |
| Sedang | `U-02`, `U-03` | Tambahkan petunjuk singkat nominal total akhir di kartu ringkasan pembayaran serta ringkas kalimat instruksi bagi pengguna baru (`Belum pernah` pesan tiket). | Mengurangi tingkat kesulitan saat memeriksa Asuransi dan total bayar (`T2`). |
| Rendah | Metodologi Uji | Lakukan sesi observasi *think-aloud* `P1`–`P3` dan beri pengarahan agar responden membaca butir negatif kuesioner SUS dengan cermat. | Menghilangkan bias pengisian seragam (*straight-lining*) pada evaluasi lanjutan. |

## 6. Perbandingan `PRD only` vs `PRD+UX Skill`

- **Skor Kemudahan Tugas (SEQ `1–7`)**: `PRD+UX Skill` secara deskriptif memperoleh rata-rata kemudahan lebih tinggi pada seluruh tugas (`T1 = 6,67`, `T2 = 6,67`, `T3 = 6,50`) dibandingkan `PRD Only` (`T1 = 5,67`, `T2 = 6,00`, `T3 = 5,33`), dan menghasilkan akurasi penyebutan total `T2` yang lebih tinggi (`5/6` vs `4/6`).
- **Skor SUS (`0–100`)**: `PRD Only` = **`50,00`** (`SD 0,00`) vs `PRD+UX Skill` = **`48,75`** (`SD 3,06`), selisih berpasangan `-1,25` (`SD 3,06`). Pengaruh urutan: Varian A (`47,50` vs `50,00`), Varian B (`50,00` vs `50,00`). **Tidak ada klaim signifikansi statistik** karena `n = 6` (`< 10`) dan hampir seluruh responden (`5/6`) memberi angka `5` seragam untuk seluruh item positif maupun negatif.
- **Preferensi Eksplisit**: `PRD Only` = `3` (`50,0%`), `Sama saja` = `2` (`33,3%`), `PRD+UX Skill` = `1` (`16,7%`), dengan alasan utama `"simple"`, `"mudah di pahami"`, `"sama saja"`.
- **Perbedaan vs Uji Teknis Otomatis**: Meskipun skor kemudahan per tugas (`SEQ`) dan pengujian teknis live (`18/18 AC PASS`, Lighthouse Accessibility `100` vs `94`, W3C HTML `0` vs `3` error) mengunggulkan `PRD+UX Skill`, preferensi eksplisit dan skor SUS sampel kecil `n = 6` belum menunjukkan keunggulan konsisten—terutama karena gejala *straight-lining* kuesioner dan belum adanya observasi langsung `P1`–`P3`.

## 7. Keterbatasan Penelitian

1. **Ukuran Sampel Kecil (`n = 6`)**: Statistik inferensial tidak dapat diklaim bermakna; seluruh temuan bersifat deskriptif awal.
2. **Gejala *Straight-Lining* pada Kuesioner SUS**: Lima dari enam responden memilih angka `5` untuk ke-10 butir SUS (termasuk 5 butir bernada negatif), sehingga secara matematis menghasilkan skor SUS tepat `50,00`.
3. **Observasi Langsung `P1`–`P3` Belum Tersedia (`TODO`)**: Belum ada data observasi tatap muka (`05-observasi-usability/`) untuk menggali penyebab kesenjangan antara skor `SEQ` (`PRD+UX` lebih tinggi) dengan preferensi (`PRD Only` lebih banyak dipilih pada `n = 6`).
4. **Sifat Data Ilustrasi**: Seluruh skenario memakai tarif dan pembayaran simulasi tanpa transaksi keuangan nyata.
