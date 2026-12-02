#!/bin/bash
# Appelé par chaque tâche DolphinScheduler : ./run_step.sh <etape>
set -euo pipefail
cd "${PROJET_DIR:-/opt/projet-taxi}"     # chemin du dépôt cloné
case "$1" in
  sedona)      python processing/sedona_processing.py ;;
  postgis)     python storage/load_postgis.py ;;
  mongodb)     python storage/load_mongodb.py ;;
  indicateurs) python analytics/indicateurs.py && python analytics/flux_od.py ;;
  carte)       python analytics/carte_finale.py ;;
  *) echo "étape inconnue: $1"; exit 1 ;;
esac
