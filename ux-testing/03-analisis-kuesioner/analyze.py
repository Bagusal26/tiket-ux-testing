#!/usr/bin/env python3
"""
Skrip Analisis Kuesioner Pengujian UX (Within-Subject: Varian A & Varian B)

Membaca data nyata `responses_varianA.csv` dan `responses_varianB.csv`,
menghitung metrik keberhasilan tugas, SEQ, SUS standar, preferensi,
pengaruh urutan varian, pengkodean tematik jawaban terbuka, serta
menghasilkan grafik PNG dan laporan `analisis-kuesioner.md`.
"""

from __future__ import annotations

import argparse
import math
import sys
from pathlib import Path
from typing import Dict, List, Tuple

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

try:
    from scipy import stats as scipy_stats
except ImportError:
    scipy_stats = None


CONSENT_ACCEPTED_KEYWORDS = ("ya", "setuju", "agree")

THEMES: List[Tuple[str, Tuple[str, ...]]] = [
    ("Kejelasan Layanan Tambahan", ("asuransi", "mobil", "layanan tambahan", "tambahan", "opsional", "centang", "otomatis")),
    ("Transparansi Harga & Biaya", ("harga", "total", "biaya", "rincian", "selisih", "mahal", "rp")),
    ("Kemudahan Alur & Navigasi", ("alur", "mudah", "cepat", "navigasi", "langkah", "kembali", "ubah")),
    ("Bahasa, Label, & Bantuan", ("bahasa", "label", "istilah", "bantuan", "bingung", "jelas", "informasi")),
    ("Tampilan & Keterbacaan Mobile", ("tampilan", "layar", "ponsel", "hp", "tombol", "warna", "ukuran", "kecil")),
]


def resolve_real_csv_paths(script_dir: Path) -> Tuple[Path, Path]:
    candidates_a = [
        script_dir / "responses_varianA.csv",
        script_dir.parent / "01-kuesioner" / "responses_varianA.csv",
    ]
    candidates_b = [
        script_dir / "responses_varianB.csv",
        script_dir.parent / "01-kuesioner" / "responses_varianB.csv",
    ]

    path_a = next((p for p in candidates_a if p.is_file()), None)
    path_b = next((p for p in candidates_b if p.is_file()), None)

    if path_a is None or path_b is None:
        missing = []
        if path_a is None:
            missing.append("responses_varianA.csv")
        if path_b is None:
            missing.append("responses_varianB.csv")
        print(
            "GALAT: Berkas data kuesioner nyata tidak ditemukan: "
            + ", ".join(missing)
            + ".\n"
            + "Letakkan ekspor Google Form nyata di ux-testing/03-analisis-kuesioner/ "
            + "atau ux-testing/01-kuesioner/ sebelum menjalankan analisis.\n"
            + "Skrip dihentikan agar tidak menghasilkan laporan tanpa data nyata.",
            file=sys.stderr,
        )
        sys.exit(1)

    return path_a, path_b


def compute_sus_series(df: pd.DataFrame, prefix: str) -> pd.Series:
    total = pd.Series(0.0, index=df.index)
    for idx in range(1, 11):
        col = f"{prefix}_sus_{idx}"
        vals = pd.to_numeric(df[col], errors="coerce")
        if idx % 2 == 1:
            total = total + (vals - 1.0)
        else:
            total = total + (5.0 - vals)
    return total * 2.5


def normalize_variant(df: pd.DataFrame, variant: str) -> pd.DataFrame:
    out = pd.DataFrame(index=df.index)
    out["varian"] = variant
    for col in ("timestamp", "persetujuan", "usia", "status", "frekuensi_pesan", "perangkat"):
        out[col] = df[col].astype(str).str.strip() if col in df.columns else ""

    if variant == "A":
        # Website 1 = PRD Only, Website 2 = PRD+UX
        map_prd_only, map_prd_ux = "w1", "w2"
    else:
        # Website 1 = PRD+UX, Website 2 = PRD Only
        map_prd_only, map_prd_ux = "w2", "w1"

    for cond_name, src_prefix in (("prd_only", map_prd_only), ("prd_ux", map_prd_ux)):
        for t in ("t1", "t2", "t3"):
            out[f"{cond_name}_{t}_status"] = df[f"{src_prefix}_{t}_status"].astype(str).str.strip()
            out[f"{cond_name}_{t}_seq"] = pd.to_numeric(df[f"{src_prefix}_{t}_seq"], errors="coerce")
            if t in ("t2", "t3"):
                out[f"{cond_name}_{t}_total"] = df[f"{src_prefix}_{t}_total"].astype(str).str.strip()
        out[f"{cond_name}_sus"] = compute_sus_series(df, src_prefix)

    def map_pref(val: str) -> str:
        low = str(val).strip().lower()
        if "website 1" in low:
            return "PRD Only" if variant == "A" else "PRD+UX Skill"
        if "website 2" in low:
            return "PRD+UX Skill" if variant == "A" else "PRD Only"
        if "sama" in low:
            return "Sama saja"
        return str(val).strip() or "Tidak diisi"

    out["preferensi_decoded"] = df["preferensi"].apply(map_pref)
    for col in ("alasan_preferensi", "bagian_membingungkan", "saran"):
        out[col] = df[col].fillna("").astype(str).str.strip() if col in df.columns else ""

    return out


def classify_success(status: str) -> str:
    low = status.strip().lower()
    if "tidak" in low or "gagal" in low:
        return "Tidak berhasil"
    if "kesulitan" in low:
        return "Ya, dengan kesulitan"
    if "mudah" in low or low.startswith("ya"):
        return "Ya, mudah"
    return "Tidak diketahui"


def thematic_coding(series: pd.Series) -> List[Tuple[str, int, List[str]]]:
    theme_hits: Dict[str, List[str]] = {name: [] for name, _ in THEMES}
    theme_hits["Lainnya"] = []

    for raw in series:
        text = str(raw).strip()
        if not text or text.lower() in ("nan", "-", "tidak ada", "none"):
            continue
        low = text.lower()
        matched = False
        for name, keywords in THEMES:
            if any(kw in low for kw in keywords):
                theme_hits[name].append(text)
                matched = True
        if not matched:
            theme_hits["Lainnya"].append(text)

    results = [(name, len(quotes), quotes[:3]) for name, quotes in theme_hits.items() if len(quotes) > 0]
    results.sort(key=lambda x: x[1], reverse=True)
    return results


def save_charts(combined: pd.DataFrame, charts_dir: Path) -> None:
    charts_dir.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({"figure.dpi": 140, "font.size": 9})

    # 1. Profil responden (perangkat & status)
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.8))
    combined["status"].value_counts().plot(kind="bar", ax=axes[0], color="#222222", edgecolor="#000000")
    axes[0].set_title("Status Responden")
    axes[0].set_ylabel("Jumlah")
    axes[0].tick_params(axis="x", rotation=20)

    combined["perangkat"].value_counts().plot(kind="bar", ax=axes[1], color="#666666", edgecolor="#000000")
    axes[1].set_title("Perangkat Pengisian")
    axes[1].set_ylabel("Jumlah")
    axes[1].tick_params(axis="x", rotation=20)
    plt.tight_layout()
    plt.savefig(charts_dir / "profil_responden.png")
    plt.close(fig)

    # 2. Success rate per tugas (Ya, mudah + Ya, dengan kesulitan)
    tasks = ["t1", "t2", "t3"]
    labels = ["Tugas 1", "Tugas 2", "Tugas 3"]
    sr_only = []
    sr_ux = []
    for t in tasks:
        s1 = combined[f"prd_only_{t}_status"].apply(classify_success)
        s2 = combined[f"prd_ux_{t}_status"].apply(classify_success)
        sr_only.append((s1 != "Tidak berhasil").mean() * 100.0)
        sr_ux.append((s2 != "Tidak berhasil").mean() * 100.0)

    x = range(len(tasks))
    w = 0.35
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.bar([i - w / 2 for i in x], sr_only, width=w, label="PRD Only", color="#999999", edgecolor="#000000")
    ax.bar([i + w / 2 for i in x], sr_ux, width=w, label="PRD+UX Skill", color="#111111", edgecolor="#000000")
    ax.set_xticks(list(x))
    ax.set_xticklabels(labels)
    ax.set_ylim(0, 110)
    ax.set_ylabel("Tingkat Keberhasilan (%)")
    ax.set_title("Tingkat Keberhasilan Tugas (Success Rate)")
    ax.legend()
    plt.tight_layout()
    plt.savefig(charts_dir / "success_rate_tugas.png")
    plt.close(fig)

    # 3. SEQ rata-rata per tugas
    seq_only = [combined[f"prd_only_{t}_seq"].mean() for t in tasks]
    seq_ux = [combined[f"prd_ux_{t}_seq"].mean() for t in tasks]
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.bar([i - w / 2 for i in x], seq_only, width=w, label="PRD Only", color="#999999", edgecolor="#000000")
    ax.bar([i + w / 2 for i in x], seq_ux, width=w, label="PRD+UX Skill", color="#111111", edgecolor="#000000")
    ax.set_xticks(list(x))
    ax.set_xticklabels(labels)
    ax.set_ylim(0, 7.5)
    ax.set_ylabel("Rata-rata SEQ (1–7)")
    ax.set_title("Perbandingan Skor Kemudahan (SEQ)")
    ax.legend()
    plt.tight_layout()
    plt.savefig(charts_dir / "seq_rata_rata.png")
    plt.close(fig)

    # 4. Skor SUS perbandingan
    fig, ax = plt.subplots(figsize=(6.5, 4))
    means = [combined["prd_only_sus"].mean(), combined["prd_ux_sus"].mean()]
    sds = [
        combined["prd_only_sus"].std(ddof=1) if len(combined) > 1 else 0.0,
        combined["prd_ux_sus"].std(ddof=1) if len(combined) > 1 else 0.0,
    ]
    ax.bar(["PRD Only", "PRD+UX Skill"], means, yerr=sds, capsize=5, color=["#999999", "#111111"], edgecolor="#000000")
    ax.set_ylim(0, 105)
    ax.set_ylabel("Skor SUS (0–100)")
    ax.set_title("Rata-rata Skor SUS & Simpangan Baku")
    plt.tight_layout()
    plt.savefig(charts_dir / "sus_perbandingan.png")
    plt.close(fig)

    # 5. Preferensi & Pengaruh urutan varian
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.8))
    combined["preferensi_decoded"].value_counts().plot(kind="bar", ax=axes[0], color="#333333", edgecolor="#000000")
    axes[0].set_title("Preferensi Keseluruhan")
    axes[0].set_ylabel("Jumlah Responden")
    axes[0].tick_params(axis="x", rotation=15)

    order_sus = combined.groupby("varian")[["prd_only_sus", "prd_ux_sus"]].mean()
    order_sus.plot(kind="bar", ax=axes[1], color=["#999999", "#111111"], edgecolor="#000000")
    axes[1].set_title("Rata-rata SUS Menurut Urutan Varian")
    axes[1].set_ylabel("Skor SUS")
    axes[1].set_ylim(0, 105)
    axes[1].tick_params(axis="x", rotation=0)
    plt.tight_layout()
    plt.savefig(charts_dir / "preferensi_dan_urutan.png")
    plt.close(fig)


def fmt_num(val: float) -> str:
    if val is None or math.isnan(val):
        return "-"
    return f"{val:.2f}"


def generate_markdown(combined: pd.DataFrame, is_synthetic: bool) -> str:
    n = len(combined)
    lines: List[str] = []
    if is_synthetic:
        lines.append("> **PERINGATAN: HASIL UJI SKRIP DARI DATA SINTETIS — JANGAN DIPAKAI DI LAPORAN RESMI.**\n")
    lines.append("# Hasil Analisis Kuesioner Pengujian UX\n")
    lines.append(f"- **Total Responden Valid (Menyetujui)**: `{n}` (Varian A: `{(combined['varian'] == 'A').sum()}`, Varian B: `{(combined['varian'] == 'B').sum()}`)\n")

    lines.append("## 1. Profil Responden\n")
    for col, title in (("usia", "Rentang Usia"), ("status", "Status"), ("frekuensi_pesan", "Frekuensi Pesan Tiket"), ("perangkat", "Perangkat")):
        lines.append(f"### {title}\n")
        vc = combined[col].value_counts()
        lines.append("| Kategori | Jumlah | Persentase |\n| --- | ---: | ---: |\n")
        for k, v in vc.items():
            pct = (v / n) * 100.0 if n > 0 else 0.0
            lines.append(f"| {k} | {v} | {pct:.1f}% |\n")
        lines.append("\n")

    lines.append("![Profil Responden](grafik/profil_responden.png)\n\n")

    lines.append("## 2. Keberhasilan Tugas & Skor SEQ\n\n")
    lines.append("| Tugas | Kondisi | Ya, mudah | Ya, dgn kesulitan | Tidak berhasil | Total Berhasil (%) | SEQ Rata-rata (SD) |\n")
    lines.append("| --- | --- | ---: | ---: | ---: | ---: | ---: |\n")
    for t_key, t_label in (("t1", "T1 (Tanpa Layanan)"), ("t2", "T2 (Asuransi)"), ("t3", "T3 (Ubah Layanan)")):
        for cond, cond_label in (("prd_only", "PRD Only"), ("prd_ux", "PRD+UX Skill")):
            cls = combined[f"{cond}_{t_key}_status"].apply(classify_success)
            c_easy = int((cls == "Ya, mudah").sum())
            c_hard = int((cls == "Ya, dengan kesulitan").sum())
            c_fail = int((cls == "Tidak berhasil").sum())
            sr = ((c_easy + c_hard) / n * 100.0) if n > 0 else 0.0
            seq = combined[f"{cond}_{t_key}_seq"]
            seq_mean = seq.mean()
            seq_sd = seq.std(ddof=1) if n > 1 else 0.0
            lines.append(f"| {t_label} | {cond_label} | {c_easy} | {c_hard} | {c_fail} | {sr:.1f}% | {fmt_num(seq_mean)} ({fmt_num(seq_sd)}) |\n")
    lines.append("\n![Success Rate](grafik/success_rate_tugas.png)\n\n![SEQ](grafik/seq_rata_rata.png)\n\n")

    lines.append("## 3. Skor SUS & Uji Statistik Berpasangan\n\n")
    sus_only = combined["prd_only_sus"]
    sus_ux = combined["prd_ux_sus"]
    diff = sus_ux - sus_only
    sd_only = sus_only.std(ddof=1) if n > 1 else 0.0
    sd_ux = sus_ux.std(ddof=1) if n > 1 else 0.0
    sd_diff = diff.std(ddof=1) if n > 1 else 0.0

    lines.append("| Website | Rata-rata SUS | Simpangan Baku |\n| --- | ---: | ---: |\n")
    lines.append(f"| PRD Only | {fmt_num(sus_only.mean())} | {fmt_num(sd_only)} |\n")
    lines.append(f"| PRD+UX Skill | {fmt_num(sus_ux.mean())} | {fmt_num(sd_ux)} |\n")
    lines.append(f"| **Selisih Berpasangan (PRD+UX - PRD Only)** | **{fmt_num(diff.mean())}** | **{fmt_num(sd_diff)}** |\n\n")

    if n >= 10 and scipy_stats is not None:
        t_stat, t_p = scipy_stats.ttest_rel(sus_ux, sus_only, nan_policy="omit")
        try:
            w_stat, w_p = scipy_stats.wilcoxon(sus_ux, sus_only)
            wilcoxon_note = f"Wilcoxon signed-rank `W = {w_stat:.3f}`, `p = {w_p:.4f}`"
        except ValueError:
            wilcoxon_note = "Wilcoxon tidak dapat dihitung (semua selisih nol)"
        lines.append(f"- **Uji Berpasangan (`n = {n}`)**: Paired t-test `t = {t_stat:.3f}`, `p = {t_p:.4f}`; {wilcoxon_note}.\n\n")
    else:
        lines.append(f"- **Catatan Uji Statistik**: Ukuran sampel `n = {n}` (kurang dari `10` atau `scipy` tidak tersedia), sehingga **hanya statistik deskriptif yang dilaporkan dan tidak ada klaim signifikansi statistik**.\n\n")

    lines.append("![Perbandingan SUS](grafik/sus_perbandingan.png)\n\n")

    lines.append("## 4. Preferensi & Pengaruh Urutan Varian\n\n")
    pref_vc = combined["preferensi_decoded"].value_counts()
    lines.append("| Pilihan Preferensi | Jumlah | Persentase |\n| --- | ---: | ---: |\n")
    for k, v in pref_vc.items():
        lines.append(f"| {k} | {v} | {(v / n) * 100.0:.1f}% |\n")
    lines.append("\n### Pengaruh Urutan (Varian A vs Varian B)\n\n")
    lines.append("| Varian | Jumlah | SUS PRD Only (Mean) | SUS PRD+UX (Mean) |\n| --- | ---: | ---: | ---: |\n")
    for var in ("A", "B"):
        sub = combined[combined["varian"] == var]
        lines.append(f"| Varian {var} | {len(sub)} | {fmt_num(sub['prd_only_sus'].mean())} | {fmt_num(sub['prd_ux_sus'].mean())} |\n")
    lines.append("\n![Preferensi dan Urutan](grafik/preferensi_dan_urutan.png)\n\n")

    lines.append("## 5. Pengkodean Tematik Jawaban Terbuka\n\n")
    for col, title in (
        ("alasan_preferensi", "Alasan Preferensi"),
        ("bagian_membingungkan", "Bagian yang Membingungkan"),
        ("saran", "Saran Perbaikan"),
    ):
        lines.append(f"### {title}\n\n")
        themes = thematic_coding(combined[col])
        if not themes:
            lines.append("- *Tidak ada jawaban terbuka pada bagian ini.*\n\n")
            continue
        lines.append("| Tema | Jumlah | Contoh Kutipan |\n| --- | ---: | --- |\n")
        for t_name, cnt, quotes in themes:
            joined = "; ".join(f'"{q}"' for q in quotes)
            lines.append(f"| {t_name} | {cnt} | {joined} |\n")
        lines.append("\n")

    return "".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="Analisis kuesioner pengujian UX.")
    parser.add_argument(
        "--test-synthetic",
        action="store_true",
        help="Jalankan uji skrip memakai test-fixtures/ (output tidak menimpa laporan resmi).",
    )
    args = parser.parse_args()

    script_dir = Path(__file__).resolve().parent
    repo_root = script_dir.parent.parent

    if args.test_synthetic:
        fixtures_dir = repo_root / "test-fixtures"
        path_a = fixtures_dir / "SINTETIS-JANGAN-DIPAKAI-DI-LAPORAN-varianA.csv"
        path_b = fixtures_dir / "SINTETIS-JANGAN-DIPAKAI-DI-LAPORAN-varianB.csv"
        out_dir = fixtures_dir / "output-uji-sintetis"
        charts_dir = out_dir / "grafik"
        report_path = out_dir / "analisis-sintetis-jangan-dipakai.md"
        if not path_a.is_file() or not path_b.is_file():
            print("GALAT: Berkas uji sintetis tidak ditemukan di test-fixtures/.", file=sys.stderr)
            sys.exit(1)
    else:
        path_a, path_b = resolve_real_csv_paths(script_dir)
        out_dir = script_dir
        charts_dir = script_dir / "grafik"
        report_path = script_dir / "analisis-kuesioner.md"

    df_a = pd.read_csv(path_a)
    df_b = pd.read_csv(path_b)

    if df_a.empty and df_b.empty:
        print("GALAT: Kedua file CSV kosong (0 baris respons).", file=sys.stderr)
        sys.exit(1)

    norm_a = normalize_variant(df_a, "A")
    norm_b = normalize_variant(df_b, "B")
    combined = pd.concat([norm_a, norm_b], ignore_index=True)

    consent_mask = combined["persetujuan"].str.lower().apply(
        lambda s: any(kw in s for kw in CONSENT_ACCEPTED_KEYWORDS)
    )
    combined = combined[consent_mask].reset_index(drop=True)

    if combined.empty:
        print("GALAT: Tidak ada responden yang menyetujui persetujuan partisipasi.", file=sys.stderr)
        sys.exit(1)

    save_charts(combined, charts_dir)
    md_content = generate_markdown(combined, is_synthetic=args.test_synthetic)
    out_dir.mkdir(parents=True, exist_ok=True)
    report_path.write_text(md_content, encoding="utf-8")
    print(f"Selesai. Laporan ditulis ke: {report_path}")
    print(f"Grafik disimpan di: {charts_dir}")


if __name__ == "__main__":
    main()
