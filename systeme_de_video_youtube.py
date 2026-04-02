# youtube_summary_agent.py
from youtube_transcript_api import YouTubeTranscriptApi
from transformers import pipeline
import sys

def get_video_id(url):
    # Extrait l'ID YouTube (très basique)
    if "youtu.be" in url:
        return url.split("/")[-1].split("?")[0]
    return url.split("v=")[1].split("&")[0]

def resume_texte(texte):
    summarizer = pipeline("summarization", model="facebook/bart-large-cnn")
    # Limiter la longueur (le modèle a une taille max)
    max_chunk = 1024
    chunks = [texte[i:i+max_chunk] for i in range(0, len(texte), max_chunk)]
    resume_complet = []
    for chunk in chunks[:3]:  # limite à 3 chunks pour éviter trop de temps
        res = summarizer(chunk, max_length=150, min_length=30, do_sample=False)
        resume_complet.append(res[0]['summary_text'])
    return " ".join(resume_complet)

if __name__ == "__main__":
    url = input("URL YouTube : ")
    video_id = get_video_id(url)
    try:
        transcript = YouTubeTranscriptApi.get_transcript(video_id, languages=['fr', 'en'])
        texte_complet = " ".join([t['text'] for t in transcript])
        print("🔄 Génération du résumé...")
        summary = resume_texte(texte_complet)
        print("\n📝 RÉSUMÉ :\n", summary)
    except Exception as e:
        print("Erreur : transcription non disponible ou besoin d'API key.", e)
