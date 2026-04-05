# Test_Python
TP de réseaux réalisé en Python.

## Contenu du projet
- api.py : API REST avec FastAPI (analyse réseau, hôtes, ports)
- app.py : Interface web avec Streamlit
- hosts.py : Affichage des hôtes disponibles d’un réseau
- hosts_save.py : Sauvegarde des hôtes dans un fichier texte

## Prérequis
- Python 3.x
- fastapi
- uvicorn
- streamlit

## Exécution

### Lancer l’API :
```bash
uvicorn api:app --reload
``
