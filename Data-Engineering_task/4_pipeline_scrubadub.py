import requests
from bs4 import BeautifulSoup
import duckdb
import scrubadub

def sanitize_text(text):
    return scrubadub.clean(text)

URLS = [
    "https://example.com",
    "https://www.python.org",
    "https://www.southampton.ac.uk"
]

con = duckdb.connect("uni_details.duckdb")
con.execute("CREATE TABLE IF NOT EXISTS training_corpus(id INTEGER, clean_text TEXT)")
row = con.execute("SELECT COALESCE(MAX(id), 0) FROM training_corpus").fetchone()
last_id = row[0] if row and row[0] is not None else 0
to_insert = []
total = 0

last_id += 1
to_insert.append((last_id, sanitize_text("Contact us at user@soton.ac.uk")))
total += 1

for url in URLS:
    try:
        r = requests.get(url, timeout=10)
        if r.status_code != 200:
            continue
    except:
        continue
    soup = BeautifulSoup(r.text, "html.parser")
    h1 = soup.h1.get_text(strip=True) if soup.h1 else ""
    ps = [p.get_text(strip=True) for p in soup.find_all("p")]
    items = [h1] + ps if h1 else ps
    for text in items:
        last_id += 1
        to_insert.append((last_id, sanitize_text(text)))
    total += len(items)

if to_insert:
    con.executemany("INSERT INTO training_corpus VALUES (?, ?)", to_insert)

print(total)
rows = con.execute("SELECT * FROM training_corpus").fetchall()
for row in rows:
    print(row)




# Note - i have used the ai for this codes fully 