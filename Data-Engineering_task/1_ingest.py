import requests

r = requests.get('https://example.com')
# payload = {'200': 'ok'}
# r.json()
# r = requests.post('https://example.com/', data={'200','OK'})
# print(r.url)
# r.json()
if r.status_code == 200:
    print("OK")
    html_content = r.text
    with open("raw_source.html", "w", encoding="utf-8") as f:
        f.write(html_content) 
else: 
    print(r.raise_for_status)   

