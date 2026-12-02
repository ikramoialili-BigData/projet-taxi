"""Exécute analytics/indicateurs.sql sur PostGIS et enregistre chaque résultat en CSV.
Usage (depuis la racine du projet, conteneur PostGIS démarré) :
    python analytics/indicateurs.py
Sortie : analytics/resultats/<nom>.csv  (utiles pour le rapport)
"""
import os
import re
import pathlib
import pandas as pd
import psycopg2

CONN = dict(
    host=os.getenv("PGHOST", "localhost"),
    port=int(os.getenv("PGPORT", "5433")),
    database=os.getenv("PGDATABASE", "taxi_db"),
    user=os.getenv("PGUSER", "taxi_user"),
    password=os.getenv("PGPASSWORD", "taxi_password"),
)

HERE = pathlib.Path(__file__).parent
OUT = HERE / "resultats"
OUT.mkdir(exist_ok=True)

sql = (HERE / "indicateurs.sql").read_text(encoding="utf-8")
blocs = re.split(r"^-- name:\s*(\w+)\s*$", sql, flags=re.M)

con = psycopg2.connect(**CONN)
cur = con.cursor()
for name, query in zip(blocs[1::2], blocs[2::2]):
    cur.execute(query.strip())
    df = pd.DataFrame(cur.fetchall(), columns=[d[0] for d in cur.description])
    df.to_csv(OUT / f"{name}.csv", index=False, encoding="utf-8-sig")
    print(f"\n=== {name} ===")
    print(df.to_string(index=False))
cur.close()
con.close()
print("\nRésultats enregistrés dans", OUT)
