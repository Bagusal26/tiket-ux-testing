# tiket-ux-testing — Paket Pengujian UX (`tiket-prd-only` vs `tiket-prd-ux-skill`)

Paket instrumen, protokol observasi, dan skrip analisis pengujian ketergunaan (*within-subject*) untuk tugas kuliah **Rekayasa Interaksi** pada studi kasus pemesanan tiket pesawat (fokus halaman **Layanan Tambahan**).

## Prinsip Integritas Data

- **Dilarang keras** mengisi respons kuesioner, catatan observasi, kutipan partisipan, maupun bukti penyebaran palsu/dummy di dalam laporan.
- Seluruh angka pada `03-analisis-kuesioner/` dan `04-analisis-ux/` hanya boleh dihitung dari berkas nyata `responses_varianA.csv` dan `responses_varianB.csv` hasil penyebaran kuesioner asli.
- Berkas di `test-fixtures/` bertanda `SINTETIS-JANGAN-DIPAKAI-DI-LAPORAN` semata-mata untuk menguji skrip Python dan tidak pernah dibaca untuk laporan resmi.

## Struktur Folder (Sesuai Ketentuan Pengujian UX Worksheet 13)

```text
ux-testing/
├── 01-kuesioner/            # (5.1) Panduan Google Form Varian A & B, versi cetak HTML/PDF, template CSV
├── 02-bukti-penyebaran/     # (5.2) Bukti penyebaran kuesioner (foto/video/tangkapan layar — unggah sendiri)
├── 03-analisis-kuesioner/   # (5.3) Skrip Python (pandas + matplotlib) & output analisis-kuesioner.md
├── 04-analisis-ux/          # (5.4) Analisa UX gabungan (analisis-ux.md)
└── 05-observasi-usability/  # (5.4) Protokol Worksheet 13 (skrip moderator, persetujuan, lembar, P1-P3)
test-fixtures/               # Data sintetis khusus uji skrip (bukan untuk laporan)
```

## Tautan Website yang Diuji (`TODO`)

- **Repo PRD Only**: `TODO: Isi URL deploy tiket-prd-only`
- **Repo PRD + UX Skill**: `TODO: Isi URL deploy tiket-prd-ux-skill`
- **Pemetaan Varian (Rahasia Peneliti — jangan beritahukan ke responden)**:
  - **Varian A**: `Website 1` = PRD Only, `Website 2` = PRD + UX Skill
  - **Varian B**: `Website 1` = PRD + UX Skill, `Website 2` = PRD Only

## Cara Menjalankan Analisis Kuesioner (Setelah Ada Data Nyata)

```bash
cd ux-testing/03-analisis-kuesioner
pip install -r requirements.txt
# Letakkan responses_varianA.csv dan responses_varianB.csv di folder ini atau di ../01-kuesioner/
python analyze.py
```
