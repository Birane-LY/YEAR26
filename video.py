import asyncio
from playwright.async_api import async_playwright
import subprocess
import os

async def capture_video():
    print("🎬 Démarrage du studio d'enregistrement...")
    
    async with async_playwright() as p:
        # 1. On ouvre le navigateur sur votre fichier index.html
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={'width': 1920, 'height': 1080})
        
        # Remplacez par le chemin complet de votre fichier index.html
        path = "file://" + os.path.abspath("index.html")
        await page.goto(path)

        # 2. Préparation de FFmpeg pour recevoir les images
        # Assurez-vous d'avoir un fichier 'musique.mp3' dans votre dossier !
        cmd = [
            'ffmpeg', '-y', '-f', 'image2pipe', '-vcodec', 'png', '-r', '30', '-i', '-',
            '-i', 'assets/audio/musique.mp3', # Chemin vers votre musique
            '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-shortest',
            'Voeux_Simplon_2025.mp4'
        ]
        
        process = subprocess.Popen(cmd, stdin=subprocess.PIPE)

        print("📸 Capture des frames en cours (durée : 15s)...")
        # 3. On capture l'écran pendant 15 secondes (450 images à 30fps)
        for i in range(450):
            screenshot = await page.screenshot(type='png')
            process.stdin.write(screenshot)
        
        process.stdin.close()
        process.wait()
        await browser.close()
        print("✅ Vidéo 'Voeux_Simplon_2026.mp4' générée avec succès !")

if __name__ == "__main__":
    asyncio.run(capture_video())

    import subprocess
import os

def generate_video(output_name="vœux_simplon_2025.mp4"):
    # Commande FFmpeg complexe pour assembler :
    # 1. Le flux vidéo capturé de l'UI (via Playwright)
    # 2. La piste audio Mbalax/Kora
    # 3. Le filigrane Simplon Sénégal
    
    cmd = [
        'ffmpeg', '-y',
        '-f', 'image2pipe', '-vcodec', 'png', '-i', '-', # Entrée des frames
        '-i', 'assets/audio/mbalax_fusion.mp3',         # Entrée audio
        '-c:v', 'libx264', '-pix_fmt', 'yuv420p',
        '-preset', 'slow', '-crf', '18',                # Qualité visuelle max
        '-c:a', 'aac', '-shortest',
        output_name
    ]
    
    process = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    return process

print("🚀 Moteur de rendu Simplon prêt...")