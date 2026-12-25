# Remotion Video

Gunakan untuk brief kreatif, karakter, storyboard dan proyek Remotion. Satu skill ini memuat 50 preset, bukan 50 komposisi siap render. Baca WAJIBBACA.md sebelum memakai atau membagikan. Paket pihak lain, gratis, dilarang dijual ulang. Sertakan pemberitahuan asli tanpa perubahan.

## Pilih satu preset

1. Baca catalog.md. Cocokkan ID lama, jenis video atau nama karakter dengan daftar. Misalnya “ayat harian” cocok dengan remotion_islami_ayat_harian di kategori islami. Jika dua pilihan sama kuat dan mengubah isi, tanyakan satu hal pembeda. Jangan membuat path dari input bebas.
2. Baca references/bersama.md, references/<kategori>.md dan presets/<kategori>/<id>.md untuk pilihan itu saja. Ganti {karakter} dengan nama pemandu pada preset. Ketentuan kategori, terutama verifikasi sumber, berlaku juga untuk adaptasi.
3. Ikuti brief pengguna. Durasi, aspek, karakter dan gaya preset adalah titik awal. Angka Full HD 30 fps di preset merupakan profil referensi, bukan default VM. Untuk naskah atau storyboard saja, berhenti setelah menyerahkan hasil yang diminta.

## Sebelum produksi

- Catat dalam brief: ID preset, rasio, durasi, bahasa, props terisi, bukti untuk klaim, aset yang tersedia, hak pakai, serta apa yang masih kurang. Minta hanya bahan yang memengaruhi hasil. Jangan menandai aset siap berdasarkan nama file saja.
- Pilih kompleksitas bersama pengguna. Ringan: teks, bentuk SVG dan satu aksi per adegan. Standar: rig karakter, ekspresi dan parallax. Kompleks: beberapa pemeran dan simulasi berlapis. Pertahankan gerak yang menjelaskan cerita pada semua profil. Untuk profil kompleks, uji bagian terberat 2–3 detik sebelum render penuh. Metrik VM opsional, hanya untuk laporan. Mulai tanpa ambang RAM, swap, CPU atau disk. Jangan menunggu atau menghentikan proses berdasarkan metrik tersebut.
- Profil referensi 1080p30 bukan setelan wajib. Catat resolusi dan fps produksi aktual di project. Ketentuan teknis di bawah mengungguli angka contoh pada preset.

## Validasi sebelum render

Dari project setelah memuat production.env, ganti ID dan path sesuai brief. Pisahkan props isi dari pengaturan runtime dan animasi.

```bash
K="$HOME/workspace/custom-skills/remotion_video"
"$P/python-venv/bin/python" -B "$K/preflight.py" remotion_edukasi_sains_eksperimen props.json
```

- Setelah durasi VO terkunci, hitung total frame dan waktu masuk adegan dari timestamp aktual. Contoh: tambahkan --frames 1524 --cuts 240 600 1032 untuk 63,5 detik pada 24 fps dengan batas contoh 10, 25 dan 43 detik. reviewFrames berisi indeks berbasis nol untuk diperiksa. Akhir eksklusif. Jangan menyalin batas contoh ke rekaman lain. Helper memeriksa struktur props dan urutan batas, bukan isi atau hasil visual.
- Cek tipe dan kompilasi di project. Jika muncul “Assignment to constant variable”, periksa lokasi penugasan. Utamakan nilai turunan dari frame tanpa state lintas frame. Ulangi still yang gagal, jangan mengubah CORE.

## Produksi

- Simpan ID preset, naskah, props JSON, aset berizin dan storyboard di project pengguna. Isi nilai contoh dengan data terverifikasi. Jangan menebak kutipan, testimoni, tanggal, sumber berita atau angka. Tandai simulasi. Bedakan aset yang sudah tersedia dari daftar kebutuhan.
- Pertahankan satu desain karakter sepanjang episode. Setiap adegan menunjukkan aksi, perubahan dan hasil. Gunakan siluet bila membantu demonstrasi. Hindari gerak dekoratif yang mengganggu bacaan. Periksa teks Arab, arah tulisan, subtitle dan area aman pada ukuran ponsel.
- Gunakan rekaman yang diizinkan. Jangan menganggap musik, lirik atau efek sudah disertakan. Sinkronkan dengan rekaman final dan hormati jeda. Jika bahan penting belum tersedia, minta bahannya sebelum menjanjikan render.
- Untuk render, cari video_production dan adapter Remotion lewat muse.skill_search. Gunakan CORE terpasang, satu worker CPU, 24 fps, 1280×720 atau 720×1280 sesuai rasio. Full HD hanya bila diminta setelah benchmark, maksimal 30 fps. Jangan menginstal ulang runtime. Adaptasi komposisi sesuai props dan adegan, bukan sekadar mengganti judul template lama.
- Untuk tutorial yang sesuai, gunakan motion_graphics_explainer mode remotion atau vertical. Jangan memaksakan template tutorial pada komik atau cerita. Ikuti kontrak project dan QA skill produksi yang dipakai.
- Untuk CLI Remotion gunakan --concurrency=1 saat render video, bukan pada still. Jalankan still berurutan. Periksa siluet rambut, detail wajah dan tebal garis pada ukuran ponsel. Periksa still tiap pose utama dan uji cuplikan 2–3 detik yang melintasi aksi tersulit. Still tidak membuktikan kontinuitas gerak. Gunakan ulang bundle lokal bila tersedia dan kode, props, timing serta aset belum berubah.
- Catat sumber VO, jumlah kata mentah dan terkoreksi, cue SRT, waktu still, cuplikan, render, QA, frame, FPS serta memori bila terukur. Bedakan kesalahan preset, kode project dan runtime.
- Periksa preview awal, tengah, transisi dan akhir. Cocokkan urutan adegan, caption, audio, keterbacaan dan hak distribusi. Periksa MP4 H.264 dengan FFprobe dan decode penuh. Serahkan hanya output yang diminta, sebutkan preset dan hal yang belum teruji. Jangan mengklaim render selesai jika hanya ada brief.
