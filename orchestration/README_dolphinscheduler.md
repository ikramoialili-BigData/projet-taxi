# Workflow DolphinScheduler (Binôme 4)

Lancer (standalone, Docker) :
docker run -d --name dolphinscheduler -p 12345:12345 apache/dolphinscheduler-standalone-server:<version 3.x>
UI : http://localhost:12345/dolphinscheduler/ui  (admin / dolphinscheduler123 par défaut, à vérifier)

Projet > Workflow > Créer, 5 tâches de type SHELL :

| Tâche          | Script                                                    | Dépend de              |
|----------------|-----------------------------------------------------------|------------------------|
| t1_sedona      | bash /opt/projet-taxi/orchestration/run_step.sh sedona      | -                      |
| t2_postgis     | bash /opt/projet-taxi/orchestration/run_step.sh postgis     | t1_sedona              |
| t3_mongodb     | bash /opt/projet-taxi/orchestration/run_step.sh mongodb     | t1_sedona              |
| t4_indicateurs | bash /opt/projet-taxi/orchestration/run_step.sh indicateurs | t2_postgis, t3_mongodb |
| t5_carte       | bash /opt/projet-taxi/orchestration/run_step.sh carte       | t4_indicateurs         |

Puis : enregistrer > mettre en ligne > Exécuter (ou planifier avec un cron, ex. toutes les heures).
Si DolphinScheduler tourne dans Docker, monter le dépôt : -v <chemin du projet>:/opt/projet-taxi
(le conteneur doit aussi avoir Python et les dépendances de requirements.txt).
