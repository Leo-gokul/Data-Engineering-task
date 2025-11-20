from bs4 import BeautifulSoup
import json

f= open("raw_source.html",'r')
# print(f.read())
html_doc=f.read()
soup= BeautifulSoup(html_doc,'html.parser')
# print(f"{soup.prettify()}\n{soup.h1}\n{soup.p}\n")
h1_text = soup.h1.get_text(strip=True) if soup.h1 else ""
p_texts = [p.get_text(strip=True) for p in soup.find_all("p")]
clean_output = [h1_text] + p_texts
print(clean_output)
with open("clean_text.json", "w", encoding="utf-8") as f:
    # f.write(clean_text)
    json.dump(clean_output, f, indent=4, ensure_ascii=False)