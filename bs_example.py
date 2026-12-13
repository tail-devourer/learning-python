import csv
import requests
from bs4 import BeautifulSoup

r = requests.get(
    "https://www.goodreads.com/quotes",
    headers={
        "User-Agent": "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:160.0) Gecko/20100101 Firefox/160.0"
    }
)

soup = BeautifulSoup(r.text, "lxml")
quote_divs = soup.select("div.quoteText")

with open("quotes.csv", 'w', newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["quote", "authorOrTitle"])

    for quote_div in quote_divs:
        q = quote_div.get_text(separator='\0').splitlines()
        quote_text = '\n'.join(q[1].strip().split('\0'))

        a = quote_div.select(".authorOrTitle")
        author_name = ' '.join(i.get_text(strip=True) for i in a)

        w.writerow([quote_text, author_name])
