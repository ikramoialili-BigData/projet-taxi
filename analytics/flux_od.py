"""Flux origine-destination et zones d'arrivée (depuis le Parquet, car PostGIS ne contient
pas DOLocationID). Usage : python analytics/flux_od.py   (depuis la racine du projet)
Sortie : analytics/resultats/top_flux_od.csv et top_zones_arrivee.csv
"""
import pathlib
import pandas as pd
import geopandas as gpd

trips = pd.read_parquet("data/processed_trips.parquet")
print("Colonnes du Parquet :", trips.columns.tolist())
if "DOLocationID" not in trips.columns:
    raise SystemExit("DOLocationID absent du Parquet : demander au Binôme 1 de l'ajouter.")

zones = pd.DataFrame(
    gpd.read_file("data/taxi_zones/taxi_zones/taxi_zones.shp")[["LocationID", "zone", "borough"]]
)
out = pathlib.Path("analytics/resultats")
out.mkdir(parents=True, exist_ok=True)

od = (trips.groupby(["PULocationID", "DOLocationID"]).size()
      .reset_index(name="nb_trajets")
      .merge(zones.add_suffix("_origine"), left_on="PULocationID", right_on="LocationID_origine")
      .merge(zones.add_suffix("_destination"), left_on="DOLocationID", right_on="LocationID_destination")
      .sort_values("nb_trajets", ascending=False))
od = od[["zone_origine", "borough_origine", "zone_destination", "borough_destination", "nb_trajets"]]
od.head(20).to_csv(out / "top_flux_od.csv", index=False, encoding="utf-8-sig")
print("\n=== Top 15 flux origine -> destination ===")
print(od.head(15).to_string(index=False))

arr = (trips.groupby("DOLocationID").size().reset_index(name="nb_arrivees")
       .merge(zones, left_on="DOLocationID", right_on="LocationID")
       .sort_values("nb_arrivees", ascending=False)[["zone", "borough", "nb_arrivees"]])
arr.head(10).to_csv(out / "top_zones_arrivee.csv", index=False, encoding="utf-8-sig")
print("\n=== Top 10 zones d'arrivée ===")
print(arr.head(10).to_string(index=False))
