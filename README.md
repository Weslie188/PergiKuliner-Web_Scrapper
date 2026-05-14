# PergiKuliner Web Scraper 🍽️

Repository ini berisi kumpulan skrip Python untuk melakukan *web scraping* data ulasan dan rating restoran dari situs **PergiKuliner**. Proyek ini menggunakan kombinasi **Selenium** dan **BeautifulSoup4** untuk mengambil data secara dinamis dan menyimpannya ke dalam format CSV.

## 🚀 Fitur

Terdapat 3 skrip utama dengan fungsi yang berbeda-beda:

1. **`InputManual_Scrap.py`** Skrip ini meminta pengguna untuk memasukkan nama restoran, lokasi, dan sub-lokasi secara manual. Skrip kemudian akan membangun URL secara otomatis dan mengikis (*scrape*) seluruh ulasan dari restoran tersebut.
2. **`InputLink_Scrap.py`** Skrip ini lebih langsung; pengguna hanya perlu memasukkan/menyalin URL halaman restoran PergiKuliner, dan skrip akan mengikis semua halaman ulasan dari URL tersebut.
3. **`Web_Scrapper_All.py`** Skrip otomatisasi skala besar. Skrip ini pertama-tama akan mengumpulkan semua URL restoran dari halaman pencarian utama PergiKuliner, kemudian mengunjungi setiap URL satu per satu untuk mengikis data ulasannya.

## 🛠️ Prasyarat (Prerequisites)

Sebelum menjalankan skrip ini, pastikan Anda telah menginstal:
* [Python 3.x](https://www.python.org/downloads/)
* Browser **Google Chrome** (karena skrip menggunakan ChromeDriver via Selenium)

## 📦 Instalasi

1. *Clone* repository ini ke komputer Anda:
   ```bash
   git clone [https://github.com/USERNAME_ANDA/pergikuliner-scraper.git](https://github.com/USERNAME_ANDA/pergikuliner-scraper.git)
   cd pergikuliner-scraper
