# Test Fixtures (DATA SINTETIS — BUKAN UNTUK LAPORAN)

> **PERINGATAN KERAS**: Seluruh berkas di folder ini adalah data **SINTETIS** untuk memastikan skrip `analyze.py` berjalan tanpa error sintaks/kolom.
> **JANGAN PERNAH** memakai angka dari folder ini dalam `03-analisis-kuesioner/analisis-kuesioner.md` maupun `04-analisis-ux/analisis-ux.md`.

Cara menguji skrip secara terisolasi:
```bash
cd ux-testing/03-analisis-kuesioner
python analyze.py --test-synthetic
```
Output uji akan ditulis ke `test-fixtures/output-uji-sintetis/` yang diabaikan oleh `.gitignore`.
