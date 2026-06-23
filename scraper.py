import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import random

class WebScraper:
    def __init__(self, base_url):
        self.base_url = base_url
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        self.data = []

    def fetch_page(self, url):
        try:
            print(f"Fetching: {url}")
            response = requests.get(url, headers=self.headers, timeout=10)
            response.raise_for_status()
            return BeautifulSoup(response.text, 'html.parser')
        except requests.exceptions.RequestException as e:
            print(f"Error fetching {url}: {e}")
            return None

    def extract_data(self, soup):
        # This is a generic example. Modify selectors based on target website
        items = soup.find_all('article', class_='product-item')
        
        for item in items:
            title = item.find('h2').text.strip() if item.find('h2') else 'N/A'
            price = item.find('span', class_='price').text.strip() if item.find('span', class_='price') else 'N/A'
            
            self.data.append({
                'Title': title,
                'Price': price,
                'Timestamp': pd.Timestamp.now()
            })

    def run(self, pages=1):
        for i in range(1, pages + 1):
            url = f"{self.base_url}?page={i}"
            soup = self.fetch_page(url)
            
            if soup:
                self.extract_data(soup)
                
            # Respectful scraping delay
            time.sleep(random.uniform(1, 3))

    def export_to_csv(self, filename='output.csv'):
        if not self.data:
            print("No data to export.")
            return
            
        df = pd.DataFrame(self.data)
        df.to_csv(filename, index=False)
        print(f"Successfully exported {len(self.data)} records to {filename}")

if __name__ == "__main__":
    # Example usage
    TARGET_URL = "http://books.toscrape.com/catalogue/category/books_1/index.html"
    
    scraper = WebScraper(TARGET_URL)
    scraper.run(pages=2)
    scraper.export_to_csv('scraped_books.csv')
