import requests
from bs4 import BeautifulSoup


URL = "https://www.bbc.com/news"


response = requests.get(URL)
if response.status_code != 200:
    print("Failed to retrieve webpage")
    exit()


soup = BeautifulSoup(response.text, "html.parser")


headlines = []
for h in soup.find_all("h2"):   
    text = h.get_text().strip()
    if text and len(text) > 5:  
        headlines.append(text)


with open("headlines.txt", "w", encoding="utf-8") as file:
    for line in headlines:
        file.write(line + "\n")

print(f" Scraped {len(headlines)} headlines. Saved to headlines.txt")
