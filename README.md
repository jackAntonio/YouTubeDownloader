# 🎬 YouTube Downloader - Application Desktop

Une application desktop élégante pour télécharger des vidéos YouTube en MP3, MP4 ou meilleure qualité.

## 🚀 Démarrage rapide

### **Lancement de l'application :**

#### Option 1 (Recommandée - Sans console)
```
Double-cliquez sur: YouTube Downloader.vbs
```
L'application se lance sans fenêtre console.

#### Option 2 (Avec console)
```
Double-cliquez sur: YouTube Downloader.bat
```
Affiche une console pour les messages d'erreur.

#### Option 3 (Ligne de commande)
```powershell
python Downloadyt.py
```

---

## 📋 Configuration requise

### Dépendances Python
Les packages suivants sont automatiquement installés :
- **customtkinter** - Interface moderne
- **yt-dlp** - Téléchargement vidéo
- **FFmpeg** - Conversion audio (pour MP3)

### Installation des dépendances
Si ce n'est pas fait automatiquement:
```powershell
pip install customtkinter yt-dlp
```

---

## 🔧 Installation de FFmpeg (Important pour MP3)

Le téléchargement en **MP3** nécessite FFmpeg.

### Installation automatique
```powershell
python install_ffmpeg.py
```
Cela télécharge et installe FFmpeg automatiquement.

### Installation manuelle
Si le script échoue, téléchargez FFmpeg depuis:
https://ffmpeg.org/download.html

Puis placez `ffmpeg.exe` et `ffprobe.exe` dans l'un de ces dossiers:
- `C:\ffmpeg\`
- `C:\Program Files\ffmpeg\bin\`
- `C:\Users\VP\Downloads\ffmpeg_install\ffmpeg_bin\`

---

## ✨ Fonctionnalités

| Fonctionnalité | Description |
|---|---|
| 🎵 **MP3** | Extrait l'audio en MP3 (320 kbps) |
| 🎥 **MP4** | Télécharge la vidéo en MP4 |
| ⭐ **Meilleure qualité** | Fusionne vidéo + audio en haute définition |
| 📊 **Barre de progression** | Affiche l'avancement du téléchargement |
| 📁 **Sélecteur de dossier** | Choisissez l'emplacement de sauvegarde |
| 🎬 **Titre vidéo** | Affiche le titre avant de télécharger |
| 🎨 **Design YouTube** | Thème sombre élégant |
| ⚡ **Sans gel** | Utilise threading pour réactivité |

---

## 🎨 Interface

```
╔═════════════════════════════════════════╗
║  ▶ YouTube Downloader                  ║
║  Fast & Easy Video Download            ║
├─────────────────────────────────────────┤
║                                         ║
║  Video URL                              ║
║  [Paste YouTube URL here...]            ║
║                                         ║
║  Download Format                        ║
║  [MP4 (Video) ▼]                        ║
║                                         ║
║  📹 Titre de la vidéo                   ║
║                                         ║
║  Progress                               ║
║  [████████░░░░░░░░░░░]  50%             ║
║                                         ║
║  🟢 Ready                               ║
║                                         ║
║  📁 Browse                              ║
║                                         ║
║  [    ⬇ DOWNLOAD    ]                  ║
║                                         ║
╚═════════════════════════════════════════╝
```

---

## 🐛 Dépannage

### Erreur : "FFmpeg not found"
```
Solution: Exécutez python install_ffmpeg.py
```

### L'application se ferme immédiatement
```
Solution: Utilisez YouTube Downloader.bat pour voir les erreurs
```

### Impossible de télécharger certaines vidéos
```
Solution: Essayez avec un autre format ou URL différente
Les vidéos bloquées régionnalement ne peuvent pas être téléchargées
```

### Fichiers créés dans un dossier aléatoire
```
Solution: Utilisez le bouton "📁 Browse" pour choisir le dossier
```

---

## 📂 Fichiers du projet

```
Programmation python/
├── Downloadyt.py                        # Application principale
├── YouTube Downloader.vbs               # Lanceur sans console
├── YouTube Downloader.bat               # Lanceur avec console
├── install_ffmpeg.py                    # Installation de FFmpeg
├── setup_desktop.py                     # Configuration desktop
└── README.md                            # Ce fichier
```

---

## 🔐 Sécurité

- ✅ Aucune connexion internet requise après le téléchargement
- ✅ Les vidéos sont téléchargées directement depuis YouTube
- ✅ Pas de publicités ou de suivi
- ✅ Code source ouvert et modulaire

---

## ⌨️ Raccourcis clavier

| Clavier | Action |
|---|---|
| `Ctrl+L` | Focus sur champ URL (si implémenté) |
| `Enter` | Lancer le téléchargement |

---

## 🎓 Structure du code

```python
# Principaux composants:

YouTubeDownloaderApp          # Classe principale
├── __init__()                # Initialisation UI
├── build_ui()                # Construction interface
├── fetch_video_info()        # Récupération infos vidéo
├── start_download()          # Début téléchargement
├── download_video()          # Téléchargement en thread
└── progress_hook()           # Mise à jour barre progression
```

---

## 💡 Conseils d'utilisation

1. **URL valides:**
   - `youtube.com/watch?v=...` ✅
   - `youtu.be/...` ✅
   - `youtube.com/playlist?list=...` ❌ (playlists non supportées)

2. **Formats recommandés:**
   - MP3 pour les musiques/podcasts
   - MP4 pour la plupart des vidéos
   - Meilleure qualité pour archive/édition

3. **Emplacement de sauvegarde:**
   - Par défaut: `C:\Users\...\Downloads\`
   - Changez via le bouton "📁 Browse"

---

## 📝 Logs et erreurs

Les erreurs s'affichent:
1. Dans la barre de statut (rouge)
2. Dans une fenêtre popup
3. Dans la console (si .bat utilisé)

---

## 🚀 Performance

- **Vitesse:** Dépend de votre connexion internet
- **Utilisation RAM:** ~100-200 MB
- **Processus:** Threading (pas de gel UI)

---

## 📞 Support

Erreurs courantes:

| Erreur | Cause | Solution |
|---|---|---|
| `Invalid URL` | Lien YouTube invalide | Copiez une URL valide |
| `FFmpeg not found` | FFmpeg manquant | Exécutez `install_ffmpeg.py` |
| `Permission denied` | Dossier verrouillé | Changez le dossier de destination |
| `403 Forbidden` | Vidéo bloquée | Utilisez un VPN ou autre vidéo |

---

## 📄 License

Libre d'utilisation - GNU GPL

---

## 🎉 Profitez du téléchargement!

Créée avec ❤️ en Python 🐍
