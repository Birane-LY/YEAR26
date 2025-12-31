import os
from gtts import gTTS

def generate_cinematic_audio():
    # Création du dossier si inexistant
    if not os.path.exists('assets/audio/voix'):
        os.makedirs('assets/audio/voix')

    # Texte de la lettre à cœur ouvert
    lettre_texte = (
        "Avons-nous vraiment osé être nous-mêmes cette année ? "
        "On a souvent eu peur du regard de l'autre. Mais 2025 sera différent. "
        "On s'aime comme on est, avec nos failles et nos éclats. "
        "On se fout du jugement. On passe à l'action. On crée. "
        "C’est une promesse qu’on se fait. Le Sénégal ne regarde plus le futur. Il le construit."
    )

    print("🎙️ Enregistrement de la voix off 'Inspiration'...")
    
    # Génération via gTTS (en français avec un débit posé)
    tts = gTTS(text=lettre_texte, lang='fr', slow=False)
    tts.save("assets/audio/voix/lettre_coeur.mp3")
    
    print("✅ Fichier audio prêt : assets/audio/voix/lettre_coeur.mp3")

if __name__ == "__main__":
    generate_cinematic_audio()