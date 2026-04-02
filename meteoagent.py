# meteo_agent.py
import requests
import json

API_KEY = "https://history.openweathermap.org/data/2.5/history/city?lat={lat}&lon={lon}&type=hour&start={start}&end={end}&appid={API key}"  # Remplace par ta clé gratuite

def get_meteo(ville):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={ville}&appid={API_KEY}&units=metric&lang=fr"
    rep = requests.get(url)
    if rep.status_code == 200:
        data = rep.json()
        temp = data['main']['temp']
        desc = data['weather'][0]['description']
        return temp, desc
    else:
        return None, None

def conseil_tenue(temp, desc):
    if temp < 5:
        return "❄️ Très froid : doudoune, bonnet, gants."
    elif temp < 15:
        return "🍂 Frais : veste, pull, écharpe."
    elif temp < 25:
        if "pluie" in desc:
            return "☔ Doux mais pluvieux : imperméable + parapluie."
        return "👕 Agréable : t-shirt, pantalon léger."
    else:
        return "🕶️ Chaud : shorts, lunettes de soleil, casquette."

if __name__ == "__main__":
    ville = input("Nom de la ville : ")
    temp, desc = get_meteo(ville)
    if temp is not None:
        print(f"\n🌡️ {ville} : {temp}°C, {desc}")
        print("👔 Conseil :", conseil_tenue(temp, desc))
    else:
        print("❌ Ville introuvable ou clé API invalide.")
