from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from bs4 import BeautifulSoup
import csv, time

# Tambahkan baris import ini
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Inisialisasi driver hanya sekali
options = Options()
options.add_argument("--headless")
driver = webdriver.Chrome(options=options)
wait = WebDriverWait(driver, 10)

# ================================================
# FASE 1: MENGAMBIL DAFTAR URL RESTORAN
# ================================================
print("FASE 1: Memulai proses pengambilan URL restoran...")

all_restaurants_urls = []
page_number = 1
base_url_list = "https://pergikuliner.com/restaurants"
base_domain = "https://pergikuliner.com"
search_params = "?default_search=&search_name_cuisine=&search_place="

while True:
    url_to_scrape = f"{base_url_list}{search_params}&page={page_number}"
    print(f"Mengambil URL dari halaman: {url_to_scrape}...")
    
    driver.get(url_to_scrape)
    time.sleep(3)
    
    soup = BeautifulSoup(driver.page_source, "html.parser")
    restaurant_containers = soup.find_all(class_="item-info")

    if not restaurant_containers:
        print("Selesai mengambil semua URL. Lanjut ke fase 2.")
        break
    
    for container in restaurant_containers:
        try:
            restaurant_link_element = container.find('h3', class_='item-name').find('a')
            restaurant_url_relative = restaurant_link_element.get('href')
            full_url = f"{base_domain}{restaurant_url_relative}"
            all_restaurants_urls.append(full_url)
        except:
            continue
            
    page_number += 1

print(f"Total {len(all_restaurants_urls)} URL berhasil dikumpulkan.")

# ================================================
# FASE 2: SCRAPING DATA DARI SETIAP URL RESTORAN
# ================================================
print("\nFASE 2: Memulai proses scraping ulasan dari setiap URL...")

all_reviews_data = []

for restaurant_url in all_restaurants_urls:
    print(f"Mengambil ulasan dari: {restaurant_url}...")
    
    # Kunjungi URL restoran dan ambil nama restoran
    driver.get(restaurant_url)
    time.sleep(3)
    soup = BeautifulSoup(driver.page_source, "html.parser")
    
    restaurant_name_element = soup.find(class_="heading")
    restaurant_name = restaurant_name_element.get_text(strip=True).strip() if restaurant_name_element else "N/A"
    print(f"  > Nama Restoran: {restaurant_name}")

    # Looping untuk mengambil semua ulasan dari halaman restoran ini
    review_page_number = 1
    while True:
        url_to_scrape_review = f"{restaurant_url}?page={review_page_number}"
        print(f"  > Mengambil data dari halaman review: {url_to_scrape_review}...")
        
        driver.get(url_to_scrape_review)
        time.sleep(3)
        
        soup_review = BeautifulSoup(driver.page_source, "html.parser")
        review_elements = soup_review.find_all(itemprop="reviewBody")
        
        if not review_elements:
            print("  > Semua ulasan telah diambil dari restoran ini.")
            break
        
        name_elements = soup_review.select('a[itemprop="url"] span[itemprop="name"]')
        rating_elements = soup_review.find_all(class_="item-rating-result")
        
        for i in range(len(review_elements)):
            review_text = review_elements[i].get_text(strip=True)
            user_name = name_elements[i].get_text(strip=True) if i < len(name_elements) else "N/A"
            rating = rating_elements[i].find('span').get_text(strip=True) if i < len(rating_elements) and rating_elements[i].find('span') else "N/A"
            
            all_reviews_data.append([restaurant_name, user_name, rating, review_text])
            
        review_page_number += 1

# ================================================
# SIMPAN SEMUA DATA KE SATU FILE CSV
# ================================================
print("\nMenyimpan semua data ulasan ke dalam reviews_data.csv...")

with open('all_reviews_data.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['Restaurant Name', 'User Name', 'Rating', 'Review'])
    for review_data in all_reviews_data:
        writer.writerow(review_data)

driver.quit()
print(f"{len(all_reviews_data)} total ulasan berhasil disimpan di all_reviews_data.csv")