import requests
from bs4 import BeautifulSoup

url = "https://ng.indeed.com/jobs?q=python"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers)

soup = BeautifulSoup(response.text, "lxml")

print(soup.prettify()[:1000])


job_cards = soup.find_all("h2")

for job in job_cards:
    print(job.text.strip())

job_cards = soup.find("li")

if job_cards:
    company_name = job_cards.find("h2")
    print(company_name.text)
else:
    print("Job card not found")

