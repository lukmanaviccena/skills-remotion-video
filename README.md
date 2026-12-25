# Remotion Video untuk Muse

Satu skill, [50 preset](custom-skills/remotion_video/catalog.md). Masing-masing kategori berisi sepuluh preset: Islami, edukasi, komik, komedi, serta kreatif dan bisnis. Paket berisi panduan produksi dan contoh props, bukan komponen React, video atau aset karakter siap pakai.

## Instalasi

Salin seluruh folder `remotion_video` dari `custom-skills/` ke `~/workspace/custom-skills/`. Cari `remotion_video` lewat `muse.skill_search`. Skill dimuat saat dicari. ID lama adalah kunci katalog, bukan nama skill terpasang. Instalasi baru tidak menghapus 50 folder versi lama. Tinjau modifikasi lokal sebelum mengarsipkannya di luar folder discovery.

## Contoh

> Pakai remotion_video, preset remotion_edukasi_sains_eksperimen. Buat storyboard vertikal 45 detik tentang embun pada gelas dingin. Sertakan props dan daftar aset. Jangan render dulu.

Mulai dari [SKILL.md](custom-skills/remotion_video/SKILL.md). Periksa paket dengan `python check.py`. Katalog dan CSV asli di `your_files/` adalah referensi versi lama. Profil produksi mengikuti panduan skill aktif.

## Pemeriksaan lokal

Dari root repo, jalankan `python -B custom-skills/remotion_video/preflight.py remotion_edukasi_sains_eksperimen props.json` dengan props isi buatanmu. Helper Python standar memeriksa field terhadap preset terpilih dan dapat mencantumkan frame sebelum serta sesudah batas adegan. Batas dihitung dari timeline project, bukan dideteksi dari MP4.

## Ketentuan

Adaptasi paket pihak lain. Gratis, dilarang dijual ulang. Baca dan sertakan [WAJIBBACA.md](WAJIBBACA.md) apa adanya saat membagikan ulang. Periksa izin aset secara terpisah.
