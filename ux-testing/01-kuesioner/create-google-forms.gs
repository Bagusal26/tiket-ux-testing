/**
 * Google Apps Script (FormApp + SpreadsheetApp) untuk membuat secara otomatis:
 * 1. Google Form Kuesioner Pengujian UX — Varian A (Website 1 = PRD Only, Website 2 = PRD+UX Skill)
 * 2. Google Form Kuesioner Pengujian UX — Varian B (Website 1 = PRD+UX Skill, Website 2 = PRD Only)
 * Beserta 2 Google Spreadsheet respons yang terpisah.
 *
 * Sumber instrumen:
 * - ux-testing/01-kuesioner/kuesioner-varianA.md
 * - ux-testing/01-kuesioner/kuesioner-varianB.md
 * - ux-testing/01-kuesioner/kuesioner-varianA-cetak.html
 * - ux-testing/01-kuesioner/kuesioner-varianB-cetak.html
 *
 * CATATAN:
 * Jalankan fungsi `buatSemuaFormPengujianUX()` di https://script.google.com
 * menggunakan akun Google Anda sendiri. Jangan menuliskan password/token apa pun di file ini.
 */

var URL_PRD_ONLY = 'https://tiket-prd-only-production.up.railway.app';
var URL_PRD_UX = 'https://tiket-prd-ux-skill-production.up.railway.app';

var DESKRIPSI_PEMBUKA =
  'Terima kasih telah berpartisipasi dalam penelitian tugas kuliah Rekayasa Interaksi. ' +
  'Anda akan mencoba dua situs simulasi pemesanan tiket pesawat (Website 1 dan Website 2) ' +
  'dengan data ilustrasi (bukan transaksi nyata dan tidak memungut biaya apa pun). ' +
  'Estimasi waktu pengisian: 10–15 menit.';

var PERNYATAAN_SUS = [
  'Saya berpikir akan menggunakan situs web ini lagi.',
  'Saya merasa situs web ini rumit untuk digunakan.',
  'Saya merasa situs web ini mudah digunakan.',
  'Saya membutuhkan bantuan dari orang lain atau teknisi dalam menggunakan situs web ini.',
  'Saya merasa fitur-fitur situs web ini berjalan dengan semestinya.',
  'Saya merasa ada banyak hal yang tidak konsisten (tidak serasi pada situs web ini).',
  'Saya merasa orang lain akan memahami cara menggunakan situs web ini dengan cepat.',
  'Saya merasa situs web ini membingungkan.',
  'Saya merasa tidak ada hambatan dalam menggunakan situs web ini.',
  'Saya perlu membiasakan diri terlebih dahulu sebelum menggunakan situs web ini.',
];

var TUGAS_LIST = [
  {
    kode: 'Tugas 1',
    instruksi:
      '"Pesan tiket Surabaya-Denpasar untuk 1 orang sampai muncul konfirmasi, tanpa menambah layanan apa pun."',
    mintaTotal: false,
    petunjukTotal: '',
  },
  {
    kode: 'Tugas 2',
    instruksi:
      '"Pesan tiket yang sama dan pastikan Anda memakai Asuransi Keterlambatan, lalu sebutkan total yang harus dibayar."',
    mintaTotal: true,
    labelTotal: 'Berapa total yang harus dibayar pada Tugas 2 {SITE} menurut tampilan yang Anda lihat?',
    petunjukTotal: 'Contoh format: Rp2.333.208 (atau tulis "Tidak selesai" bila gagal).',
  },
  {
    kode: 'Tugas 3',
    instruksi:
      '"Setelah sampai halaman pembayaran, ubah keputusan Anda soal layanan tambahan lalu sebutkan total yang baru."',
    mintaTotal: true,
    labelTotal: 'Berapa total yang baru pada Tugas 3 {SITE} setelah Anda mengubah keputusan layanan tambahan?',
    petunjukTotal: 'Tuliskan nominal total terbaru yang tampil di layar (misal Rp2.083.208).',
  },
];

/**
 * Fungsi utama: membuat Form Varian A dan Form Varian B sekaligus
 * dengan spreadsheet respons terpisah, lalu mencetak seluruh URL di Execution Log.
 */
function buatSemuaFormPengujianUX() {
  var hasilA = buatFormVarianA();
  var hasilB = buatFormVarianB();

  Logger.log('=================================================================');
  Logger.log('RINGKASAN GOOGLE FORMS PENGUJIAN UX BERHASIL DIBUAT');
  Logger.log('=================================================================');
  Logger.log('[VARIAN A - Seri A]');
  Logger.log('  Judul Form      : ' + hasilA.title);
  Logger.log('  URL Pengisian   : ' + hasilA.publishedUrl);
  Logger.log('  URL Singkat     : ' + hasilA.shortUrl);
  Logger.log('  URL Edit        : ' + hasilA.editUrl);
  Logger.log('  URL Spreadsheet : ' + hasilA.spreadsheetUrl);
  Logger.log('-----------------------------------------------------------------');
  Logger.log('[VARIAN B - Seri B]');
  Logger.log('  Judul Form      : ' + hasilB.title);
  Logger.log('  URL Pengisian   : ' + hasilB.publishedUrl);
  Logger.log('  URL Singkat     : ' + hasilB.shortUrl);
  Logger.log('  URL Edit        : ' + hasilB.editUrl);
  Logger.log('  URL Spreadsheet : ' + hasilB.spreadsheetUrl);
  Logger.log('=================================================================');

  return { varianA: hasilA, varianB: hasilB };
}

/**
 * Membuat Google Form Varian A saja:
 * Website 1 = PRD Only, Website 2 = PRD + UX Skill.
 */
function buatFormVarianA() {
  return bangunFormVarian({
    varian: 'A',
    judul: 'Evaluasi Pengalaman Pemesanan Tiket Pesawat Online (Seri A)',
    namaSpreadsheet: 'Respons Kuesioner UX - Varian A (Seri A)',
    urlWebsite1: URL_PRD_ONLY,
    urlWebsite2: URL_PRD_UX,
  });
}

/**
 * Membuat Google Form Varian B saja:
 * Website 1 = PRD + UX Skill, Website 2 = PRD Only (counterbalancing).
 */
function buatFormVarianB() {
  return bangunFormVarian({
    varian: 'B',
    judul: 'Evaluasi Pengalaman Pemesanan Tiket Pesawat Online (Seri B)',
    namaSpreadsheet: 'Respons Kuesioner UX - Varian B (Seri B)',
    urlWebsite1: URL_PRD_UX,
    urlWebsite2: URL_PRD_ONLY,
  });
}

/**
 * Membangun struktur lengkap satu Google Form beserta spreadsheet respons terpisah.
 * Total pertanyaan per formulir = 45 item (+ Timestamp otomatis = 46 kolom CSV).
 */
function bangunFormVarian(config) {
  var form = FormApp.create(config.judul);
  form.setTitle(config.judul);
  form.setDescription(DESKRIPSI_PEMBUKA);
  form.setAcceptingResponses(true);
  form.setCollectEmail(false);
  form.setAllowResponseEdits(false);
  form.setShowLinkToRespondAgain(false);
  form.setProgressBar(true);
  form.setConfirmationMessage(
    'Terima kasih atas partisipasi Anda! Jawaban anonim Anda telah tercatat untuk penelitian tugas kuliah Rekayasa Interaksi.'
  );

  // =========================================================================
  // BAGIAN A: Persetujuan Sukarela dan Anonim
  // =========================================================================
  form
    .addSectionHeaderItem()
    .setTitle('Bagian A: Persetujuan Sukarela dan Anonim')
    .setHelpText(
      'Saya menyatakan bersedia berpartisipasi secara sukarela, memahami bahwa seluruh jawaban bersifat anonim, ' +
        'dan tidak ada data sensitif/pembayaran nyata yang diminta.'
    );

  var consentItem = form
    .addMultipleChoiceItem()
    .setTitle('1. Persetujuan Partisipasi')
    .setHelpText('Jika Anda memilih tidak setuju, formulir akan langsung berakhir.')
    .setRequired(true);

  consentItem.setChoices([
    consentItem.createChoice('Ya, saya setuju berpartisipasi', FormApp.PageNavigationType.CONTINUE),
    consentItem.createChoice('Tidak setuju', FormApp.PageNavigationType.SUBMIT),
  ]);

  // =========================================================================
  // BAGIAN B: Profil Responden
  // =========================================================================
  form
    .addPageBreakItem()
    .setTitle('Bagian B: Profil Responden')
    .setHelpText('Isi informasi latar belakang singkat berikut sebelum memulai uji coba situs.');

  form
    .addMultipleChoiceItem()
    .setTitle('2. Rentang Usia')
    .setChoiceValues(['< 18 tahun', '18–22 tahun', '23–27 tahun', '28–35 tahun', '> 35 tahun'])
    .setRequired(true);

  form
    .addMultipleChoiceItem()
    .setTitle('3. Status Saat Ini')
    .setChoiceValues(['Mahasiswa', 'Pekerja', 'Pelajar', 'Lainnya'])
    .setRequired(true);

  form
    .addMultipleChoiceItem()
    .setTitle('4. Frekuensi Memesan Tiket Pesawat Online')
    .setChoiceValues([
      'Belum pernah',
      '1–2 kali setahun',
      '3–5 kali setahun',
      'Lebih dari 5 kali setahun',
    ])
    .setRequired(true);

  form
    .addMultipleChoiceItem()
    .setTitle('5. Perangkat Utama yang Digunakan Saat Mengisi')
    .setChoiceValues(['Ponsel (Smartphone)', 'Laptop / Komputer Desktop', 'Tablet'])
    .setRequired(true);

  // =========================================================================
  // BAGIAN C1: Evaluasi Website 1
  // =========================================================================
  tambahkanBagianWebsite(form, {
    kodeBagian: 'Bagian C1',
    labelWebsite: 'Website 1',
    url: config.urlWebsite1,
    instruksiUmum:
      'Buka Website 1 pada tab baru (disarankan di jendela ponsel atau layar Anda saat ini). ' +
      'Kerjakan tiga tugas berikut secara berurutan, lalu jawab pertanyaan di bawah setiap tugas.',
    nomorAwal: 6,
  });

  // =========================================================================
  // BAGIAN C2: Evaluasi Website 2
  // =========================================================================
  tambahkanBagianWebsite(form, {
    kodeBagian: 'Bagian C2',
    labelWebsite: 'Website 2',
    url: config.urlWebsite2,
    instruksiUmum:
      'Tutup tab Website 1, lalu buka Website 2 pada tab baru. ' +
      'Kerjakan tiga tugas yang sama secara berurutan, lalu jawab pertanyaan di bawah setiap tugas.',
    nomorAwal: 24,
  });

  // =========================================================================
  // BAGIAN D: Preferensi & Pertanyaan Terbuka
  // =========================================================================
  form
    .addPageBreakItem()
    .setTitle('Bagian D: Preferensi & Pertanyaan Terbuka')
    .setHelpText('Bagian terakhir ini membandingkan pengalaman Anda menggunakan Website 1 dan Website 2.');

  form
    .addMultipleChoiceItem()
    .setTitle('42. Secara keseluruhan, website mana yang menurut Anda lebih mudah digunakan?')
    .setChoiceValues(['Website 1', 'Website 2', 'Sama saja'])
    .setRequired(true);

  form
    .addParagraphTextItem()
    .setTitle('43. Apa alasan Anda memilih jawaban di atas?')
    .setRequired(true);

  form
    .addParagraphTextItem()
    .setTitle('44. Bagian mana yang terasa membingungkan pada Website 1 atau Website 2?')
    .setRequired(false);

  form
    .addParagraphTextItem()
    .setTitle('45. Saran perbaikan apa yang Anda rekomendasikan untuk alur pemesanan dan layanan tambahan?')
    .setRequired(false);

  // =========================================================================
  // SPREADSHEET RESPONS TERPISAH
  // =========================================================================
  var spreadsheet = SpreadsheetApp.create(config.namaSpreadsheet);
  form.setDestination(FormApp.DestinationType.SPREADSHEET, spreadsheet.getId());

  var publishedUrl = form.getPublishedUrl();
  var shortUrl = publishedUrl;
  try {
    shortUrl = form.shortenFormUrl(publishedUrl);
  } catch (err) {
    shortUrl = publishedUrl;
  }

  return {
    varian: config.varian,
    title: config.judul,
    formId: form.getId(),
    publishedUrl: publishedUrl,
    shortUrl: shortUrl,
    editUrl: form.getEditUrl(),
    spreadsheetId: spreadsheet.getId(),
    spreadsheetUrl: spreadsheet.getUrl(),
  };
}

/**
 * Menambahkan 1 bagian evaluasi situs (Bagian C1 atau C2):
 * 3 Tugas (T1–T3) + 10 Pernyataan SUS (total 18 pertanyaan).
 */
function tambahkanBagianWebsite(form, opts) {
  var no = opts.nomorAwal;

  form
    .addPageBreakItem()
    .setTitle(opts.kodeBagian + ': Evaluasi ' + opts.labelWebsite)
    .setHelpText(
      'Tautan ' +
        opts.labelWebsite +
        ': ' +
        opts.url +
        '\n\nInstruksi Umum: ' +
        opts.instruksiUmum
    );

  for (var i = 0; i < TUGAS_LIST.length; i++) {
    var tugas = TUGAS_LIST[i];
    form
      .addSectionHeaderItem()
      .setTitle(tugas.kode + ' (' + opts.labelWebsite + ')')
      .setHelpText('Instruksi ' + tugas.kode + ': ' + tugas.instruksi);

    form
      .addMultipleChoiceItem()
      .setTitle(no + '. Apakah Anda berhasil menyelesaikan ' + tugas.kode + ' pada ' + opts.labelWebsite + '?')
      .setChoiceValues(['Ya, mudah', 'Ya, dengan kesulitan', 'Tidak berhasil'])
      .setRequired(true);
    no++;

    form
      .addScaleItem()
      .setTitle(no + '. Seberapa mudah atau sulit ' + tugas.kode + ' pada ' + opts.labelWebsite + '? (SEQ)')
      .setBounds(1, 7)
      .setLabels('Sangat sulit', 'Sangat mudah')
      .setRequired(true);
    no++;

    if (tugas.mintaTotal) {
      form
        .addTextItem()
        .setTitle(no + '. ' + tugas.labelTotal.replace('{SITE}', opts.labelWebsite))
        .setHelpText(tugas.petunjukTotal)
        .setRequired(true);
      no++;
    }
  }

  form
    .addSectionHeaderItem()
    .setTitle('Kuesioner SUS — ' + opts.labelWebsite)
    .setHelpText('Skala 1 = Sangat Tidak Setuju s.d. 5 = Sangat Setuju.');

  for (var j = 0; j < PERNYATAAN_SUS.length; j++) {
    form
      .addScaleItem()
      .setTitle(no + '. [' + opts.labelWebsite + '] ' + PERNYATAAN_SUS[j])
      .setBounds(1, 5)
      .setLabels('Sangat Tidak Setuju', 'Sangat Setuju')
      .setRequired(true);
    no++;
  }
}
