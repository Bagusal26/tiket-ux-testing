# Panduan Membuat & Mengelola Google Forms Pengujian UX (Varian A & B)

Dokumen ini menjelaskan langkah demi langkah pembuatan otomatis **Google Form Varian A** dan **Google Form Varian B** menggunakan skrip [create-google-forms.gs](create-google-forms.gs) langsung dari akun Google Anda sendiri (tanpa membagikan password atau token apa pun).

---

## 1. Cara Membuka Google Apps Script

1. Pastikan Anda sudah masuk ke akun Google Anda di browser (mis. akun Gmail / Google Workspace kampus).
2. Buka situs **Google Apps Script**: https://script.google.com
3. Klik tombol **New project** (atau **Proyek baru**) di sudut kiri atas.
4. Klik judul proyek di bagian atas (*Untitled project*), lalu ubah namanya menjadi `Generator Kuesioner UX - Worksheet 13`.

---

## 2. Cara Memasukkan Script

1. Di editor Apps Script, hapus seluruh kode bawaan yang ada di file `Code.gs` (`function myFunction() { ... }`).
2. Buka file [create-google-forms.gs](create-google-forms.gs) di repositori ini, salin **seluruh isinya** (`Ctrl+A` lalu `Ctrl+C`).
3. Tempelkan ke editor `Code.gs` di Google Apps Script (`Ctrl+V`).
4. Tekan ikon **Save** (atau `Ctrl+S`) untuk menyimpan skrip.

> **Catatan Urutan Varian**: Skrip sudah memasangkan tautan situs yang benar secara otomatis:
> - **Varian A (Seri A)**: Website 1 = `https://tiket-prd-only-production.up.railway.app`, Website 2 = `https://tiket-prd-ux-skill-production.up.railway.app`
> - **Varian B (Seri B)**: Website 1 = `https://tiket-prd-ux-skill-production.up.railway.app`, Website 2 = `https://tiket-prd-only-production.up.railway.app`

---

## 3. Cara Menjalankan Fungsi Pembuatan Form A dan B

1. Di bilah menu atas editor Apps Script, pastikan dropdown pemilih fungsi (di sebelah tombol **Debug**) terpilih pada **`buatSemuaFormPengujianUX`**.
   *(Jika Anda ingin membuat satu per satu, Anda dapat memilih `buatFormVarianA` atau `buatFormVarianB`.)*
2. Klik tombol **Run** (atau **Jalankan**).

---

## 4. Cara Memberikan Izin Akses (Otorisasi Google)

Saat pertama kali dijalankan, Google akan meminta persetujuan izin karena skrip menggunakan layanan `FormApp` dan `SpreadsheetApp` di akun Anda:

1. Akan muncul dialog *"Authorization required"* → klik **Review permissions** (Tinjau izin).
2. Pilih akun Google Anda.
3. Jika muncul layar *"Google hasn't verified this app"* (karena proyek ini Anda buat sendiri dan belum dipublikasikan ke publik):
   - Klik **Advanced** (Lanjutan) di kiri bawah.
   - Klik **Go to Generator Kuesioner UX - Worksheet 13 (unsafe)**.
4. Tinjau izin akses Google Forms dan Google Sheets, lalu klik **Allow** (Izinkan).
5. Skrip akan berjalan otomatis dan selesai dalam beberapa detik.

---

## 5. Cara Mendapatkan URL Kedua Formulir (dan Spreadsheet Respons)

1. Setelah eksekusi selesai, perhatikan panel **Execution log** (Log Eksekusi) di bagian bawah editor Apps Script.
2. Di sana akan tercetak daftar lengkap untuk **Varian A** dan **Varian B**:
   - **URL Pengisian (`publishedUrl` / `shortUrl`)** → tautan yang dibagikan ke responden.
   - **URL Edit (`editUrl`)** → tautan untuk memeriksa/mengedit formulir Anda.
   - **URL Spreadsheet (`spreadsheetUrl`)** → tautan Google Sheets terpisah untuk menampung jawaban masing-masing varian.
3. Anda juga dapat membuka https://docs.google.com/forms atau https://drive.google.com untuk melihat kedua formulir dan kedua spreadsheet baru tersebut secara langsung.

---

## 6. Cara Menguji Formulir Sebelum Disebarkan

1. Buka **URL Pengisian** Varian A dan Varian B di jendela browser baru (atau mode penyamaran / ponsel):
   - Pastikan **Bagian A** menampilkan persetujuan sukarela & anonim (tidak meminta login/email responden). Uji memilih *"Tidak setuju"* → pastikan formulir langsung menuju halaman kirim/selesai.
   - Uji memilih *"Ya, saya setuju berpartisipasi"* → lanjut ke **Bagian B** (4 pertanyaan profil).
   - Pada **Bagian C1** dan **C2**, klik tautan **Website 1** dan **Website 2** untuk memastikan urutan situs pada Varian A dan Varian B sesuai dan terbuka tanpa login.
   - Cek **Tugas 1–3**: opsi keberhasilan, skala **SEQ 1–7**, serta kolom input nominal total pada Tugas 2 dan 3.
   - Cek **10 pernyataan SUS** pada masing-masing website memiliki skala **1–5** lengkap dengan label *"Sangat Tidak Setuju"* s.d. *"Sangat Setuju"*.
   - Cek **Bagian D** memuat pilihan preferensi (`Website 1` / `Website 2` / `Sama saja`) serta 3 pertanyaan terbuka.
2. Jika Anda melakukan uji pengisian percobaan, **hapus respons uji coba tersebut** di tab *Responses* Google Form (dan barisnya di Google Sheet) **sebelum** disebarkan ke responden nyata agar data tidak tercampur.
3. Ambil screenshot halaman formulir aktif dan simpan ke folder [../02-bukti-penyebaran/](../02-bukti-penyebaran/README.md).

---

## 7. Cara Mengunduh Respons dalam Format CSV (Untuk `analyze.py`)

Setelah responden nyata selesai mengisi kedua formulir secara seimbang:

1. Buka **Google Form Varian A** → klik tab **Responses** (atau buka **Spreadsheet Varian A** dari URL log).
   - Di Google Form: klik ikon titik tiga (**⋮**) → **Download responses (.csv)**, **atau**
   - Di Google Sheets (`Form Responses 1`): pilih **File → Download → Comma Separated Values (.csv)**.
2. Simpan file hasil unduhan dengan nama **`responses_varianA.csv`** dan letakkan di [../03-analisis-kuesioner/](../03-analisis-kuesioner/) (atau di folder `01-kuesioner/` ini).
3. Ulangi langkah yang sama untuk **Varian B**, lalu simpan sebagai **`responses_varianB.csv`**.
4. **Penyesuaian Header CSV Sebelum Menjalankan `analyze.py`**:
   Ekspor bawaan Google Forms menggunakan judul pertanyaan lengkap sebagai nama kolom baris ke-1 (mis. `1. Persetujuan Partisipasi`), sedangkan skrip [../03-analisis-kuesioner/analyze.py](../03-analisis-kuesioner/analyze.py) membaca 46 nama kolom ringkas sesuai [template-responses_varianA.csv](template-responses_varianA.csv) dan [template-responses_varianB.csv](template-responses_varianB.csv).
   - Karena urutan 45 pertanyaan dari Apps Script **identik 1-banding-1** dengan 45 kolom setelah `timestamp`, Anda cukup mengganti baris header (baris ke-1) di masing-masing CSV dengan baris header dari [template-responses_varianA.csv](template-responses_varianA.csv) / [template-responses_varianB.csv](template-responses_varianB.csv) (tanpa mengubah isi jawaban responden mulai baris ke-2!).
5. Jalankan skrip analisis:
   ```bash
   cd ../03-analisis-kuesioner
   pip install -r requirements.txt
   python analyze.py
   ```
