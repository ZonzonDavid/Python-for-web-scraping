from bs4 import BeautifulSoup
import requests

def extract (page):
    headers = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Safari/537.36', "Accept-Language": "en-US,en;q=0.9","Accept": "text/html","Connection": "keep-alive"}
    url = f"https://ng.indeed.com/jobs?q=AI+engineer&l=USA&start={page}"
    session = requests.Session()
    r = session.get(url, headers=headers)
    return r.status_code

print(extract(0))
