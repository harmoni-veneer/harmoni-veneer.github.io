# Website harmoniveneer.com: catatan untuk Claude Code

## Tentang pemilik
- Pemilik: Fred (owner Harmoni Veneer / PT Bukit Damai Harmoni), **tidak bisa coding**.
- Jawab dalam **bahasa Indonesia** sederhana, satu langkah per waktu, sebutkan persis apa yang diklik.
- Konfirmasi rencana sebelum pekerjaan besar. Fred meninjau semua teks website sebelum tayang.

## Status
- Repo ini: `harmoni-veneer/harmoni-veneer.github.io` (cabang `master`), **publik sejak 29 Nov 2026**, GitHub Pages dari `master` (root, `.nojekyll`), alamat https://harmoni-veneer.github.io. harmoniveneer.com tayang dari repo ini sejak 29–30 Nov 2026 (domain masih terdaftar di Wix sampai 23 Maret 2027, DNS di Cloudflare).
- Dipindah dari cabang `website-draft` di repo `osan343/stok-rekon` pada 28/11/2026 (riwayat commit ikut). Website pribadi lama (2017) yang dulu ada di repo ini sudah dihapus atas permintaan Fred.
- 29 Nov 2026: domain dipindah ke DNS Cloudflare (nameserver tim/wally.ns.cloudflare.com diisi di Wix, domain di-unassign dari situs Wix "Harmoni Veneer EN"). Cloudflare: 4 A ke 185.199.108–111.153 + CNAME www → harmoni-veneer.github.io, semua DNS only (abu-abu). GitHub Pages custom domain harmoniveneer.com sudah diisi (file `CNAME`). 30 Nov 2026: ditambah 4 AAAA (2606:50c0:8000–8003::153). Cek DNS GitHub tetap gagal (NotServedByPagesError, sertifikat GitHub macet), jadi **https memakai Cloudflare**: semua 9 baris DNS **Proxied (oranye)**, SSL/TLS **Full**, Always Use HTTPS **On**, Browser Cache TTL **Respect Existing Headers**. Keputusan Fred: tetap pakai gembok Cloudflare. Pesan merah di GitHub Pages diabaikan; Enforce HTTPS GitHub tidak dicentang. Jangan ubah SSL ke Flexible (bisa berputar).
- Rencana selanjutnya: transfer domain dari Wix ke Cloudflare paling lambat Februari 2027, baru setelah itu langganan Wix dihentikan.
- Pratinjau terakhir: artifact Claude https://claude.ai/artifact/Q1BUBKSE8fX8Aoxvqkg4Lc

## Hubungan dengan super app
- Repo ini = situs utama (user site). Setelah domain dipasang, repo lain ikut tampil di bawah domain yang sama: `stok-rekon` di harmoniveneer.com/stok-rekon, nanti Track Order di harmoniveneer.com/order.
- Satu alamat (origin) + satu project Supabase = cukup login sekali untuk semua aplikasi. Jangan pindahkan aplikasi ke subdomain (mis. app.harmoniveneer.com) karena login tidak bisa dibagi.
- Jangan buat folder `stok-rekon/` atau `order/` di repo ini: akan bentrok dengan repo aplikasinya.

## File
- `index.html`: halaman utama (gaya terinspirasi fritz-kohl.de: putih, lapang, foto kayu selebar layar). CSS & JS di dalam file.
- `katalog.html`: katalog veneer. Data ada di dalam `<script>`: array `REKON` (31 foto stok sendiri), `FK` (37 spesies Fritz Kohl yang dijual), `LOKAL` (Jati, Mahoni, Sungkai, Mindi, foto menyusul), `LUM` (kecerahan foto untuk urutan warna).
- `img/katalog/`: foto rekon (sudah diperbaiki), `img/fk/`: foto Fritz Kohl versi web, `img/hires/`: foto asli hi-res Fritz Kohl, `img/xl/`: foto besar beranda, `img/fritz-kohl.svg`: logo Fritz Kohl.
- `tools/enhance.py`: perbaikan foto ringan (OpenCV): `python3 tools/enhance.py masuk.jpg keluar.jpg 1 900` (1 = ratakan cahaya, 900 = sisi terpanjang).
- `fonts/montserrat.woff`, `logo.png`.
- `faq.html`: Pertanyaan umum (30 Nov 2026), 24 pertanyaan dalam 5 kelompok, `<details>` buka-tutup, JSON-LD FAQPage untuk Google. Sumber teks: dokumen Claude Docs "Draft FAQ website Harmoni Veneer" (https://claude.ai/artifact/CFz2gJ5ruaCzfW2jeX5Luh) yang diedit Fred; pertanyaan yang jawabannya masih [ISI] tidak dipasang. Tautan FAQ di menu beranda/katalog dan footer.

## Keputusan yang sudah final
- Huruf Montserrat; putih, tinta walnut #231C17, aksen merah logo #A8222F, footer walnut gelap.
- Tidak menyebut FSC. Alamat hanya Kavling (Kavling DKI Blok 120 No. 1, Jl. Tekukur, Meruya, Jakarta Barat). Gudang disebut "Jakarta dan Tangerang" (Jatake tidak disebut).
- Kontak: hanya WhatsApp 6281282078823, email harmoni_veneer@yahoo.com, Instagram @harmoniveneer, jam Senin–Jumat 08.30–16.30.
- Harmoni Veneer adalah distributor Fritz Kohl untuk Indonesia; logo, foto, dan data spesies Fritz Kohl boleh dipakai. Tulisan kerja sama + logo hanya di bagian **Natural Veneer** katalog dan bagian "Mitra kami" di beranda. Veneer teknis Fritz Kohl tidak dicantumkan.
- Katalog: dua kategori, **Natural Veneer** tampil lebih dulu, lalu **Veneer Rekon**. Urutkan: nama A–Z atau warna muda ke tua. Filter: asal, warna, karakter serat. Tautan `katalog.html#natural-<kata>` membuka tab + pencarian.
- Spesies Fritz Kohl yang dijual dicentang Fred di Sheet https://claude.ai/artifact/L5YUKkHTHqkJxFzLnTThr1 (39 spesies; American Mahogany Crotch dan Red Gum dihapus dari katalog 29 Nov 2026 atas permintaan Fred, jadi 37).

## Berikutnya
- Foto hi-res Fritz Kohl (29 Nov 2026): asli di `img/hires/` (37 spesies + 9 foto suasana/close-up: fritzkohl*, walnut-log, walnut-bundle, *-closeup, figured-maple, smoke-eucalyptus-figured, belum dipakai). Versi web tegak 800 px di `img/fk/fk-<nama>.jpg`; di katalog tampil sebagai pita lebar, saat kursor di atasnya muncul foto tegak utuh (`.pop`, kolom ke-7 `FK` = 1). Semua 37 spesies sudah memakai foto hi-res (European Cherry menyusul 29 Nov 2026).
- Foto veneer lokal (Jati, Mahoni, Sungkai, Mindi) belum ada.
- Tambah foto suasana (gudang, mesin press, hasil proyek) bila Fred mengirimnya.
- Fred ingin kartu layanan **Hot press** (mungkin), **CNC & laser cutting** diganti **video yang otomatis main saat pengunjung scroll ke bagian itu** (IntersectionObserver, `muted playsinline loop`, poster foto). Tunggu video dari Fred; ingatkan dia.
- Galeri beranda (29 Nov 2026): natural (foto FK) dan rekon berselang-seling, geser otomatis tiap 3,5 detik, berhenti saat disentuh/kursor di atasnya. Peta: listing Google Maps "Harmoni Veneer" (-6.2014283, 106.7335423, place 0x2e69f7671f7a37ed:0x1e55a0bcc728e4f7), dikonfirmasi Fred 29 Nov 2026.
- Pandu transfer domain dari Wix ke Cloudflare (paling lambat Feb 2027), lalu hentikan langganan Wix.
