from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from bs4 import BeautifulSoup
import csv
import time

def scrape_reviews(driver, wait, base_url, restaurant_name="N/A"):
    """
    Fungsi untuk mengikis ulasan dari halaman web PergiKuliner.
    """
    all_reviews = []
    page_number = 1

    if restaurant_name == "N/A":
        try:
            driver.get(base_url)
            wait.until(EC.presence_of_element_located((By.CLASS_NAME, "heading")))
            soup = BeautifulSoup(driver.page_source, "html.parser")
            restaurant_name_element = soup.find(class_="heading")
            restaurant_name = restaurant_name_element.get_text(strip=True).strip() if restaurant_name_element else "N/A"
            print(f"Nama restoran ditemukan: {restaurant_name}")
        except Exception as e:
            print(f"Error saat mengambil nama restoran. Error: {e}")
            restaurant_name = "N/A"
    else:
        print(f"Menggunakan nama restoran yang diberikan: {restaurant_name}")

    while True:
        url_to_scrape = f"{base_url}?page={page_number}"
        print(f"Mengambil data dari URL: {url_to_scrape}...")
        
        driver.get(url_to_scrape)
        
        try:
            wait.until(EC.presence_of_element_located((By.CLASS_NAME, "item-rating-result")))
        except TimeoutException:
            print("Tidak ada review lagi atau halaman kosong. Looping berakhir.")
            break
        
        soup = BeautifulSoup(driver.page_source, "html.parser")
        review_elements = soup.find_all(itemprop="reviewBody")
        
        if not review_elements:
            print("Tidak ada review lagi. Looping berakhir.")
            break
        
        name_elements = soup.select('a[itemprop="url"] span[itemprop="name"]')
        rating_elements = soup.find_all(class_="item-rating-result")
        
        for i in range(len(review_elements)):
            review_text = review_elements[i].get_text(strip=True)
            user_name = name_elements[i].get_text(strip=True) if i < len(name_elements) else "N/A"
            
            if i < len(rating_elements):
                rating_span = rating_elements[i].find('span')
                rating = rating_span.get_text(strip=True) if rating_span else "N/A"
            else:
                rating = "N/A"

            all_reviews.append([restaurant_name, user_name, rating, review_text])
            
        page_number += 1

    with open('reviews_data.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Restaurant Name', 'User Name', 'Rating', 'Review'])
        writer.writerows(all_reviews)

    print(f"Selesai! {len(all_reviews)} review berhasil disimpan di reviews_data.csv")

if __name__ == "__main__":
    # Meminta input dari user
    restaurant_name = input("Masukkan nama restoran: ")
    location = input("Masukkan lokasi restoran (contoh: Jakarta, Bandung): ")
    sub_location = input("Masukkan sub-lokasi (contoh: Puri, Kebon Jeruk): ")

    # Membuat "slug" untuk URL dari input user
    restaurant_slug = restaurant_name.replace(' ', '-').lower()
    location_slug = location.replace(' ', '-').lower()
    sub_location_slug = sub_location.replace(' ', '-').lower()

    # Membangun URL dasar
    base_url = f"https://pergikuliner.com/restaurants/{location_slug}/{restaurant_slug}-{sub_location_slug}"

    print(f"URL yang akan diakses: {base_url}")

    # Inisialisasi driver hanya sekali di awal
    options = Options()
    options.add_argument("--headless")
    driver = webdriver.Chrome(options=options)
    wait = WebDriverWait(driver, 10)

    try:
        # Panggil fungsi scraping
        scrape_reviews(driver, wait, base_url, restaurant_name)
    finally:
        # Pastikan driver selalu ditutup
        driver.quit()