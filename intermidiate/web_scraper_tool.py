"""
Simple web scraper for extracting data from websites.
Supports titles, headings, links, images, and paragraphs.
"""

import requests
from bs4 import BeautifulSoup
from typing import List, Dict, Optional


class WebScraper:
    def __init__(self, url: str = None):
        self.url = url
        self.soup = None
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
    
    def fetch_page(self, url: str = None) -> bool:
        target = url or self.url
        
        if not target:
            print("[!] No URL provided")
            return False
        
        try:
            print(f"[+] Fetching: {target}...")
            resp = requests.get(target, headers=self.headers, timeout=10)
            resp.raise_for_status()
            
            self.soup = BeautifulSoup(resp.content, 'html.parser')
            self.url = target
            print("[+] Page loaded successfully")
            return True
            
        except requests.RequestException as err:
            print(f"[-] Error: {err}")
            return False
    
    def extract_title(self) -> Optional[str]:
        if not self.soup: 
            return None
        title_tag = self.soup.find('title')
        return title_tag.get_text().strip() if title_tag else "No title found"
    
    def extract_headings(self) -> Dict[str, List[str]]:
        if not self.soup: 
            return {}
        
        results = {}
        for i in range(1, 7):
            tag_name = f'h{i}'
            tags = self.soup.find_all(tag_name)
            results[tag_name] = [t.get_text().strip() for t in tags]
        
        return results
    
    def extract_links(self) -> List[Dict[str, str]]:
        if not self.soup: 
            return []
        
        link_list = []
        for link in self.soup.find_all('a', href=True):
            link_list.append({
                'text': link.get_text().strip(),
                'url': link['href']
            })
        return link_list
    
    def extract_images(self) -> List[Dict[str, str]]:
        if not self.soup: 
            return []
        
        img_list = []
        for img in self.soup.find_all('img'):
            img_list.append({
                'alt': img.get('alt', 'No alt'),
                'src': img.get('src', '')
            })
        return img_list
    
    def extract_paragraphs(self) -> List[str]:
        if not self.soup: 
            return []
        paras = [p.get_text().strip() for p in self.soup.find_all('p')]
        return [p for p in paras if p]
    
    def extract_custom(self, tag: str, class_name: str = None, id_name: str = None) -> List[str]:
        if not self.soup: 
            return []
        
        filters = {}
        if class_name: 
            filters['class_'] = class_name
        if id_name: 
            filters['id'] = id_name
        
        elements = self.soup.find_all(tag, **filters)
        return [elem.get_text().strip() for elem in elements]
    
    def display_results(self, data_type: str = 'all'):
        if not self.soup:
            print("\n[!] No data loaded. Fetch a page first.")
            return
        
        print("\n" + "="*70)
        print("SCRAPING RESULTS")
        print("="*70)
        print(f"Source: {self.url}")
        print("="*70)
        
        if data_type in ['all', 'title']:
            print(f"\nTITLE: {self.extract_title()}")
        
        if data_type in ['all', 'headings']:
            headings = self.extract_headings()
            total = sum(len(texts) for texts in headings.values())
            print(f"\nHEADINGS ({total} total):")
            print("-"*70)
            for tag, texts in headings.items():
                if texts:
                    print(f"\n  {tag.upper()}: {len(texts)} found")
                    for idx, text in enumerate(texts[:5], 1):
                        preview = text[:65] + "..." if len(text) > 65 else text
                        print(f"    {idx}. {preview}")
                    if len(texts) > 5:
                        print(f"    ... ({len(texts) - 5} more)")
        
        if data_type in ['all', 'links']:
            links = self.extract_links()
            print(f"\nLINKS ({len(links)} found):")
            print("-"*70)
            for idx, link in enumerate(links[:10], 1):
                txt = link['text'][:35] + "..." if len(link['text']) > 35 else link['text']
                url = link['url'][:45] + "..." if len(link['url']) > 45 else link['url']
                print(f"  {idx}. {txt}")
                print(f"     -> {url}")
            if len(links) > 10:
                print(f"\n  ... ({len(links) - 10} more)")
        
        if data_type in ['all', 'images']:
            images = self.extract_images()
            print(f"\nIMAGES ({len(images)} found):")
            print("-"*70)
            for idx, img in enumerate(images[:8], 1):
                alt = img['alt'][:40] + "..." if len(img['alt']) > 40 else img['alt']
                src = img['src'][:50] + "..." if len(img['src']) > 50 else img['src']
                print(f"  {idx}. {alt}")
                print(f"     {src}")
            if len(images) > 8:
                print(f"\n  ... ({len(images) - 8} more)")
        
        if data_type in ['all', 'paragraphs']:
            paras = self.extract_paragraphs()
            print(f"\nPARAGRAPHS ({len(paras)} found):")
            print("-"*70)
            for idx, para in enumerate(paras[:5], 1):
                preview = para[:90] + "..." if len(para) > 90 else para
                print(f"  {idx}. {preview}")
            if len(paras) > 5:
                print(f"\n  ... ({len(paras) - 5} more)")
        
        print("\n" + "="*70)


# Some sites that work well for testing
EXAMPLE_SITES = [
    ("Example.com", "https://example.com", "Simple test site"),
    ("Python", "https://www.python.org", "Python official site"),
    ("Wikipedia", "https://en.wikipedia.org/wiki/Python_(programming_language)", "Wikipedia article"),
    ("Quotes", "http://quotes.toscrape.com", "Quote collection"),
    ("Books", "http://books.toscrape.com", "Book catalog"),
    ("Flipkart", "https://www.flipkart.com", "Shopping site"),
]


def run_web_scraper():
    print("\n" + "="*60)
    print("WEB SCRAPER")
    print("="*60)
    print("\nNote: Some sites may block scraping")
    
    scraper = WebScraper()
    
    while True:
        print("\n" + "-"*60)
        print("OPTIONS:")
        print("-"*60)
        print("1. Enter URL")
        print("2. Use example site")
        print("3. Extract data")
        print("4. Custom search")
        print("5. View all")
        print("6. Back")
        print("-"*60)
        
        choice = input("Select: ").strip()
        
        if choice == '1':
            print("\nEnter URL (e.g. https://example.com)")
            url = input("URL: ").strip()
            if url:
                scraper.fetch_page(url)
            else:
                print("[!] No URL entered")
                
        elif choice == '2':
            print("\n" + "="*60)
            print("EXAMPLE SITES")
            print("="*60)
            for idx, (name, url, desc) in enumerate(EXAMPLE_SITES, 1):
                print(f"\n{idx}. {name}")
                print(f"   {url}")
                print(f"   ({desc})")
            
            print("\n" + "="*60)
            num = input("\nSelect site (1-6) or 0 to cancel: ").strip()
            
            if num.isdigit() and 1 <= int(num) <= len(EXAMPLE_SITES):
                name, url, desc = EXAMPLE_SITES[int(num) - 1]
                print(f"\n[+] Loading {name}...")
                scraper.fetch_page(url)
            elif num != '0':
                print("[!] Invalid selection")
            
        elif choice == '3':
            if not scraper.soup:
                print("\n[!] Load a website first (option 1 or 2)")
                continue
            
            print("\n" + "-"*50)
            print("EXTRACT:")
            print("-"*50)
            print("1. Title")
            print("2. Headings")
            print("3. Links")
            print("4. Images")
            print("5. Paragraphs")
            print("-"*50)
            sub = input("Select: ").strip()
            
            types = {'1':'title', '2':'headings', '3':'links', '4':'images', '5':'paragraphs'}
            if sub in types:
                scraper.display_results(types[sub])
            else:
                print("[!] Invalid")
        
        elif choice == '4':
            if not scraper.soup:
                print("\n[!] Load a website first")
                continue
            
            print("\n" + "-"*50)
            print("CUSTOM SEARCH")
            print("-"*50)
            print("Common tags: div, p, span, article")
            tag = input("\nHTML tag: ").strip()
            css_class = input("CSS class (optional): ").strip() or None
            
            if tag:
                found = scraper.extract_custom(tag, class_name=css_class)
                print(f"\n[+] Found {len(found)} items")
                print("-"*50)
                for idx, item in enumerate(found[:15], 1):
                    preview = item[:100] + "..." if len(item) > 100 else item
                    print(f"{idx}. {preview}")
                if len(found) > 15:
                    print(f"\n... ({len(found) - 15} more)")
            else:
                print("[!] Tag required")
        
        elif choice == '5':
            if not scraper.soup:
                print("\n[!] Load a website first")
                continue
            scraper.display_results('all')
        
        elif choice == '6':
            break
        else:
            print("\n[!] Invalid choice (1-6)")


if __name__ == "__main__":
    print("Web Scraper Tool")
    print("="*50)
    run_web_scraper()
