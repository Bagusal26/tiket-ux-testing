# Changelog

Format mengikuti [Keep a Changelog](https://keepachangelog.com/id/1.0.0/).

## [Unreleased]
### TODO
- Pengisian tautan Website 1 & Website 2 pada instrumen Google Form (`01-kuesioner/`).
- Pengumpulan respons nyata (`responses_varianA.csv` & `responses_varianB.csv`), unggah bukti penyebaran ke `02-bukti-penyebaran/`, dan pelaksanaan 3 sesi observasi langsung (`P1`–`P3`) di `05-observasi-usability/`.
- Eksekusi `python analyze.py` pada data nyata serta pengisian `04-analisis-ux/analisis-ux.md`.

## [0.1.0] - 2026-12-16
### Ditambahkan
- Struktur paket pengujian UX di `ux-testing/` (`01-kuesioner/`, `02-bukti-penyebaran/`, `03-analisis-kuesioner/`, `04-analisis-ux/`, `05-observasi-usability/`).
- Instrumen kuesioner *within-subject* seimbang Varian A & Varian B (Google Form markdown + HTML cetak + template CSV) dengan 3 tugas netral, SEQ 1–7, 10 item SUS terjemahan Indonesia baku, dan pertanyaan preferensi/terbuka.
- Protokol observasi usability untuk Worksheet 13 (`skrip-moderator.md`, `lembar-persetujuan.md`, `lembar-observasi.md`, `ringkasan-P1.md`–`P3.md`).
- Skrip analisis Python (`analyze.py`) beserta data uji sintetis terisolasi di `test-fixtures/` bertanda `SINTETIS-JANGAN-DIPAKAI-DI-LAPORAN`.
- Kerangka laporan `03-analisis-kuesioner/analisis-kuesioner.md` dan `04-analisis-ux/analisis-ux.md` tanpa data palsu (`TODO`).
