# Aturan bersama

Ganti {karakter} dengan nama pemandu dari preset. Beri setiap adegan satu fokus dan waktu baca yang cukup.

## Tujuan dan pemicu

- Minta bahan yang belum ada hanya bila ketiadaannya mengubah isi secara mendasar. Bila tidak, buat draf yang jelas dan sebutkan asumsi yang dipakai.

## Karakter utama

- Jangan mengganti wajah, usia, kostum utama, warna khas, atau properti pengenal {karakter} antar video kecuali pengguna meminta desain ulang. Bila aset karakter belum ada, buat atau minta character sheet terlebih dahulu dan pakai gambar acuan yang sama untuk semua pose.

- Karakter ini adalah pemandu fiksi untuk format video. Jangan menyajikannya sebagai tokoh nyata atau tokoh suci.

## Ciri khas skill

- Ulangi tanda pengenal {karakter}, palet warna, gaya tipografi, transisi pembuka, dan bunyi penutup yang sama pada setiap episode. Ubah hanya topik, latar pendukung, dan properti cerita.

- Tampilkan {karakter} pada tiga detik pertama, pada momen penjelasan atau punchline utama, dan pada penutup. Karakter boleh mengecil di sudut saat teks utama harus menjadi fokus, tetapi jangan hilang sepanjang video.

## Kebutuhan aset

- Siapkan character sheet {karakter} berisi tampak depan, tiga perempat, samping, dan belakang, minimal enam ekspresi, minimal enam pose, serta bentuk mulut tertutup, terbuka kecil, terbuka lebar, dan tersenyum bila karakter berbicara.

- Simpan aset karakter sebagai PNG transparan minimal 2048x2048 piksel untuk pose utama dan 1024x1024 piksel untuk stiker ekspresi. Simpan ikon dan properti sederhana sebagai SVG atau PNG transparan.

- Siapkan font judul dan font isi beserta catatan lisensinya, logo atau watermark transparan, template thumbnail, musik latar berlisensi, efek suara khas, dan file suara atau naskah TTS untuk {karakter}.

- Susun aset dalam folder `assets/karakter/`, `assets/latar/`, `assets/properti/`, `assets/ikon/`, `assets/audio/`, `assets/font/`, dan `assets/thumbnail/`. Beri nama file dengan pola `{id}_karakter_[ekspresi]-[pose]_v01.png` dan pola sejenis untuk aset lain.

- Catat sumber dan lisensi setiap foto, musik, font, dan efek suara dalam berkas `assets/LISENSI.md`. Jangan memakai aset yang hak pakainya tidak jelas untuk video publik atau komersial.

- Aset opsional yang memperkuat seri ini adalah stiker reaksi {karakter}, animasi kedip dan napas, latar bergerak, properti musiman, kostum varian bertema, dan versi karakter untuk thumbnail dengan ekspresi lebih besar.

## Prompt membuat aset karakter

- Pakai prompt negatif berikut. "Inconsistent face, changing costume, changing age, extra fingers, extra limbs, distorted hands, blurry details, random text, watermark, low resolution."

- Setelah satu desain disetujui, kunci gambar itu sebagai acuan utama. Buat pose dan ekspresi baru dari acuan tersebut, bukan dari prompt bebas yang dapat mengubah wajah {karakter}.

## Simulasi cerita dengan karakter siluet

- Selalu sediakan mode simulasi cerita di dalam video ini. Karakter tidak hanya berdiri sebagai pemandu, tetapi siluetnya bergerak dan memerankan peristiwa mengikuti narasi dari awal sampai akhir.

- Bentuk pemeran simulasi adalah siluet hitam pekat atau cokelat sangat gelap menyerupai bayangan wayang modern. Wajah tidak diberi detail, tetapi bentuk tubuh, pakaian, hijab atau rambut, dan properti khas {karakter} tetap harus terbaca dari garis luarnya.

- Pakai pustaka aksi siluet berikut sesuai kebutuhan cerita. Berjalan, berlari, berhenti, duduk, bersujud atau berdoa bila sesuai, menunjuk, mengangkat tangan, memegang properti, bekerja, memukul palu, mengangkat beban, menolong, berhadapan, mundur, jatuh, bangkit, berlayar, dan melambai.

- Bangun siluet sebagai rig SVG berlapis dengan bagian kepala, badan atau jubah, lengan atas, lengan bawah, tangan, kaki, dan properti. Putar lengan dari bahu, kaki dari pinggul dan lutut, serta badan dari pinggang agar gerakan terasa hidup dan dapat dipakai ulang antar episode.

- Animasikan siklus berjalan empat tahap, ayunan lengan berlawanan dengan kaki, naik turun badan yang halus, bayangan tanah yang mengikuti, serta parallax latar depan, tengah, dan belakang. Gunakan `interpolate` untuk posisi dan `spring` untuk lompatan, benturan, dan reaksi.

- Sinkronkan aksi dengan kata kunci narasi. Siluet mulai bergerak tepat saat peristiwa disebut, berhenti atau menoleh pada jeda penting, dan melakukan aksi puncak pada kalimat yang paling penting.

- Siapkan aset simulasi berupa rig siluet {karakter} dalam format SVG, pose netral, berjalan, duduk, berdoa atau merenung, menunjuk, bekerja, dan bangkit, ditambah siluet tokoh pendukung, hewan, kendaraan, bangunan, dan properti cerita yang dibutuhkan.

- Simpan latar simulasi dalam tiga lapisan transparan, yaitu latar jauh, latar tengah, dan latar depan, agar kamera dapat pan dan zoom tanpa membuat siluet terlihat menempel. Beri nama file dengan pola `{id}_siluet_[aksi]_v01.svg`.

- Tulis storyboard simulasi dalam props `simulationScenes` berisi narasi, aksi siluet, latar, properti, gerakan kamera, dan durasi tiap adegan. Render pratinjau siluet tanpa teks terlebih dahulu untuk memastikan cerita tetap dapat dipahami hanya dari gerakannya.

- Beri label kecil "Simulasi" pada adegan peragaan bila penonton dapat mengira gambar itu dokumentasi asli atau rupa sebenarnya dari tokoh cerita.

## Animasi penuh karakter dan latar bergerak

- Berlaku untuk semua video dari skill ini. {karakter} wajib tampil sebagai animasi sungguhan yang hidup, bukan gambar diam yang hanya digeser, diperbesar, atau dipudarkan. Mode siluet hitam tetap boleh dipakai untuk pemeran simulasi, tetapi siluet itu juga wajib bergerak luwes mengikuti cerita.

- Bangun karakter sebagai rig berlapis dengan bagian kepala, leher, torso, pinggul, bahu, siku, pergelangan tangan, lutut, pergelangan kaki, mata, alis, mulut, rambut atau hijab, pakaian, dan properti khas yang dapat bergerak sendiri sendiri.

- Beri tanda hidup pada setiap detik karakter tampil. Napas halus, kedipan mata setiap tiga sampai lima detik, lirikan mata, kemiringan kepala, gerak bahu, ayunan rambut atau hijab, lipatan pakaian, dan gerakan tangan kecil harus terus berlangsung sesuai emosi scene.

- Animasikan akting secara utuh dengan antisipasi sebelum aksi, aksi utama, follow through, overshoot ringan, dan kembali ke pose netral. Ekspresi wajah berubah bertahap dan mulut mengikuti dialog atau narasi dengan bentuk viseme yang sinkron.

- Gunakan siklus berjalan dan berlari yang benar, perpindahan berat badan, kontak kaki dengan tanah tanpa meluncur, bayangan yang mengikuti, serta interaksi nyata dengan properti seperti memegang, mendorong, mengangkat, membuka, menulis, dan meletakkan benda.

- Latar wajib bergerak pada semua scene. Susun latar jauh, latar tengah, dan latar depan sebagai lapisan parallax yang bergerak dengan kecepatan berbeda saat kamera pan, tilt, dolly, atau zoom perlahan.

- Buat lingkungan bereaksi terhadap aksi karakter. Langkah menimbulkan debu halus, palu menimbulkan getaran dan serpihan, tangan menyentuh air menimbulkan riak, benda yang ditabrak bergoyang, dan cahaya berubah mengikuti waktu serta emosi cerita.

- Jaga hierarki gerakan agar tetap nyaman ditonton. Aksi karakter adalah fokus utama, gerakan latar pendukung lebih pelan dan lebih kecil, sedangkan teks tetap stabil dan terbaca. Hindari latar bergerak yang menutupi wajah, teks Arab, subtitle, atau informasi penting.

- Implementasikan animasi di Remotion dengan komponen rig SVG, Lottie, Rive, atau video transparan yang dikendalikan frame. Gunakan `interpolate` untuk gerakan terencana, `spring` untuk reaksi dan benturan, serta fungsi gelombang deterministik untuk napas, angin, air, dan partikel agar render selalu sama.

- Sediakan props `animationState`, `emotion`, `action`, `lipSyncCues`, dan `backgroundMotion` agar pose, ekspresi, aksi, sinkronisasi mulut, dan intensitas gerakan latar dapat diganti tanpa menulis ulang komponen.

- Aset animasi wajib meliputi rig karakter berlapis, daftar pose dan ekspresi, viseme mulut, siklus berjalan, latar berlapis yang dapat diulang tanpa sambungan terlihat, partikel lingkungan, efek interaksi properti, dan efek suara langkah atau sentuhan yang sesuai.

- Periksa hasil render dalam gerakan penuh, bukan hanya gambar diam. Pastikan tidak ada kaki meluncur, tangan menembus benda, kedip yang hilang, pakaian yang kaku, latar yang membeku, atau sambungan loop yang terlihat. Jeda diam hanya boleh dipakai sebagai pilihan dramatis yang disengaja dan singkat.

## Hook dan struktur scene

- Tutup dengan satu ajakan yang sesuai tujuan video, seperti menyimpan, membagikan, menjawab, atau mencoba langkah berikutnya.

## Visual dan animasi Remotion

- Susun scene dengan `Sequence` dan `AbsoluteFill` dari Remotion. Gerakkan elemen dengan `useCurrentFrame`, `interpolate`, dan `spring` agar timing mudah diubah dari props.

- Jaga teks di area aman dari tepi dan dari antarmuka aplikasi video pendek. Gunakan kontras tinggi, ukuran huruf besar, dan maksimal dua baris teks utama dalam satu layar.

- Beri setiap scene satu aksi utama karakter. Latar, partikel, pakaian, dan properti tetap bergerak sebagai pendukung dengan intensitas lebih rendah agar pesan mudah diikuti dan dunia terasa hidup.

## Naskah, audio, dan subtitle

- Tulis naskah pendek per scene sebelum membuat komponen, lalu samakan durasi scene dengan panjang bacaan atau dialog.

- Cocokkan kata dengan rekaman final. Simpan transkrip mentah dan koreksi secara terpisah. Jangan menambahkan istilah yang tidak diucapkan ke subtitle atau membuat waktu kata dari perkiraan. Gunakan label diagram terpisah untuk istilah penjelas. Sorot hanya kata yang waktunya diketahui. Batasi dua baris dan sisakan ruang untuk wajah, label dan objek utama.
- Validasi cue SRT: awal tidak negatif, akhir setelah awal, tanpa tumpang tindih dan tidak melewati video. Tinjau kata pertama dan terakhir, jeda serta setiap perpindahan adegan pada hasil encode.

- Turunkan volume musik latar saat narasi atau dialog terdengar dan periksa tidak ada suara yang terpotong di awal atau akhir scene.
