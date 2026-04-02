# rappel_agent.py
import re
from datetime import datetime, timedelta
import json
import os

RAPPELS_FILE = "rappels.json"

def charger_rappels():
    if os.path.exists(RAPPELS_FILE):
        with open(RAPPELS_FILE, 'r') as f:
            return json.load(f)
    return []

def sauvegarder_rappels(rappels):
    with open(RAPPELS_FILE, 'w') as f:
        json.dump(rappels, f, indent=2, default=str)

def extraire_date_heure(texte):
    # Extrêmement simplifié : cherche "demain à 18h" ou "dans 2 heures"
    texte = texte.lower()
    maintenant = datetime.now()
    
    if "demain" in texte:
        jour = maintenant + timedelta(days=1)
    elif "après-demain" in texte:
        jour = maintenant + timedelta(days=2)
    else:
        jour = maintenant  # par défaut aujourd'hui
    
    heure_match = re.search(r'(\d{1,2})[h:](\d{0,2})', texte)
    if heure_match:
        heure = int(heure_match.group(1))
        minute = int(heure_match.group(2)) if heure_match.group(2) else 0
    else:
        heure, minute = 18, 0  # 18h par défaut
    
    return datetime(jour.year, jour.month, jour.day, heure, minute)

def ajouter_rappel(requete):
    # Extraire la tâche (tout avant "à" ou "demain" etc.)
    mots = requete.split()
    tache = " ".join(mots[2:]) if "rappelle-moi" in requete.lower() else requete
    date_heure = extraire_date_heure(requete)
    
    rappels = charger_rappels()
    rappels.append({"tache": tache, "date": date_heure.isoformat(), "fait": False})
    sauvegarder_rappels(rappels)
    print(f"✅ Rappel ajouté : {tache} le {date_heure.strftime('%d/%m/%Y à %H:%M')}")

if __name__ == "__main__":
    requete = input("Que veux-tu me rappeler ? (ex: Rappelle-moi d'acheter du lait demain à 18h) > ")
    ajouter_rappel(requete)
