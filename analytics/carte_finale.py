"""Carte finale Kepler.gl : zones de demande + flux origine-destination.
Usage (depuis la racine du projet) : python analytics/carte_finale.py
Sortie : visualization/carte_finale.html   (ne touche pas à carte_taxi.html)
"""
import pandas as pd
import geopandas as gpd
from keplergl import KeplerGl

trips = pd.read_parquet("data/processed_trips.parquet")

zones = gpd.read_file("data/taxi_zones/taxi_zones/taxi_zones.shp")
zones = zones.to_crs("EPSG:2263")
zones["geometry"] = zones.geometry.centroid
zones = zones.to_crs("EPSG:4326")
zones["lng"] = zones.geometry.x
zones["lat"] = zones.geometry.y
z = pd.DataFrame(zones[["LocationID", "zone", "borough", "lat", "lng"]])

# 1) Zones de demande : départs par zone
demande = (trips.groupby("PULocationID")
           .agg(nb_departs=("PULocationID", "size"),
                tarif_moyen=("fare_amount", "mean"),
                distance_moyenne=("trip_distance", "mean"))
           .reset_index()
           .merge(z, left_on="PULocationID", right_on="LocationID")
           .drop(columns=["LocationID"]))
demande[["tarif_moyen", "distance_moyenne"]] = demande[["tarif_moyen", "distance_moyenne"]].round(2)

carte = KeplerGl(height=700)
carte.add_data(data=demande, name="zones_demande")

# 2) Flux origine-destination (arcs) : top 300 paires, si DOLocationID existe
if "DOLocationID" in trips.columns:
    od = (trips.groupby(["PULocationID", "DOLocationID"]).size()
          .reset_index(name="nb_trajets"))
    od = od[od["PULocationID"] != od["DOLocationID"]].nlargest(300, "nb_trajets")
    od = (od.merge(z.add_suffix("_o"), left_on="PULocationID", right_on="LocationID_o")
            .merge(z.add_suffix("_d"), left_on="DOLocationID", right_on="LocationID_d"))
    od = od.rename(columns={"lat_o": "lat0", "lng_o": "lng0", "lat_d": "lat1", "lng_d": "lng1"})
    od = od[["zone_o", "zone_d", "nb_trajets", "lat0", "lng0", "lat1", "lng1"]]
    carte.add_data(data=od, name="flux_origine_destination")
else:
    print("DOLocationID absent du Parquet : carte sans les arcs origine-destination.")

carte.save_to_html(file_name="visualization/carte_finale.html")
print("Carte créée : visualization/carte_finale.html")
