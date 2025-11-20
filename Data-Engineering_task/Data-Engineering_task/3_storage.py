import duckdb
import json

with open("clean_text.json", "r", encoding="utf-8") as f:
    data = json.load(f)
con = duckdb.connect("sotonlm.duckdb")
con.execute("""CREATE TABLE IF NOT EXISTS training_corpus(id INTEGER,clean_text TEXT)""")
for i, text in enumerate(data):
    con.execute("INSERT INTO training_corpus VALUES (?, ?)", (i, text))
print("Inserted", len(data), "rows into DuckDB.")
