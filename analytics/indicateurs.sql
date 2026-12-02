-- Binôme 4 : indicateurs métier sur PostGIS (base taxi_db, table taxi_trips)
-- Colonnes réelles : tpep_pickup_datetime, pulocationid, pickup_zone, pickup_borough,
--                    trip_distance, fare_amount, passenger_count
-- Chaque requête commence par "-- name: ..." (lu par indicateurs.py)

-- name: vue_ensemble
SELECT COUNT(*) AS nb_courses,
       ROUND(AVG(trip_distance)::numeric, 2) AS distance_moyenne,
       ROUND(AVG(fare_amount)::numeric, 2)   AS tarif_moyen,
       ROUND(SUM(fare_amount)::numeric, 2)   AS revenu_total,
       ROUND(AVG(passenger_count)::numeric, 2) AS passagers_moyen
FROM taxi_trips;

-- name: top10_zones_demande
SELECT pickup_zone, pickup_borough, COUNT(*) AS nb_departs,
       ROUND(AVG(fare_amount)::numeric, 2) AS tarif_moyen,
       ROUND(SUM(fare_amount)::numeric, 2) AS revenu
FROM taxi_trips
WHERE pickup_zone IS NOT NULL
GROUP BY pickup_zone, pickup_borough
ORDER BY nb_departs DESC LIMIT 10;

-- name: courses_par_borough
SELECT pickup_borough, COUNT(*) AS nb_courses,
       ROUND(AVG(fare_amount)::numeric, 2) AS tarif_moyen,
       ROUND(SUM(fare_amount)::numeric, 2) AS revenu
FROM taxi_trips
GROUP BY pickup_borough
ORDER BY nb_courses DESC;

-- name: heures_de_pointe
SELECT EXTRACT(HOUR FROM tpep_pickup_datetime)::int AS heure,
       COUNT(*) AS nb_courses,
       ROUND(AVG(fare_amount)::numeric, 2) AS tarif_moyen
FROM taxi_trips
GROUP BY heure ORDER BY heure;

-- name: jours_semaine
SELECT EXTRACT(ISODOW FROM tpep_pickup_datetime)::int AS jour_iso_1_lundi,
       COUNT(*) AS nb_courses,
       ROUND(AVG(fare_amount)::numeric, 2) AS tarif_moyen
FROM taxi_trips
GROUP BY jour_iso_1_lundi ORDER BY jour_iso_1_lundi;

-- name: tranches_distance
SELECT CASE WHEN trip_distance < 1 THEN '1 : moins de 1 mile'
            WHEN trip_distance < 3 THEN '2 : 1 a 3 miles'
            WHEN trip_distance < 10 THEN '3 : 3 a 10 miles'
            ELSE '4 : plus de 10 miles' END AS tranche_distance,
       COUNT(*) AS nb_courses,
       ROUND(AVG(fare_amount)::numeric, 2) AS tarif_moyen
FROM taxi_trips
GROUP BY tranche_distance ORDER BY tranche_distance;

-- name: passagers
SELECT passenger_count, COUNT(*) AS nb_courses
FROM taxi_trips
GROUP BY passenger_count ORDER BY passenger_count;
