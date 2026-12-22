# 50 Skill Video Remotion

50 skill video Muse (`skill.yaml` + `SKILL.md`) untuk membuat video Remotion: Islami, edukasi, komik, komedi, bisnis, dan lain-lain. Tiap skill berisi brief kreatif: karakter utama beserta ciri khas, struktur scene, kebutuhan aset, simulasi cerita siluet, arah animasi, dan props awal.

Semua skill memakai `include_in_prompt: false`, jadi hanya dimuat saat dicari lewat `muse.skill_search`.

## Lisensi

Paket ini **gratis** dan bukan karya saya. Dilarang menjual ulang, dan `WAJIBBACA.md` wajib disertakan apa adanya saat dibagikan ulang. Baca [WAJIBBACA.md](WAJIBBACA.md) sebelum memakai atau membagikan.

## Isi

- `custom-skills/<nama>/` — 50 skill, masing-masing `SKILL.md` dan `skill.yaml`.
- `your_files/50-skill-video-remotion.md` — katalog seluruh skill.
- `your_files/daftar-karakter-dan-aset-50-skill-remotion.csv` — 50 karakter beserta aset yang dibutuhkan.
- `WAJIBBACA.md` — kebijakan gratis dan cara pakai.

## Pasang di Muse

Salin folder skill yang dipakai ke `~/workspace/custom-skills/<nama>/` (`SKILL.md` dan `skill.yaml` langsung di dalamnya), lalu cari lewat `muse.skill_search`.

Skill ini adalah brief, bukan pipeline produksi. Render, browser, transkripsi, dan loudness mengikuti skill produksi yang sudah terpasang.
