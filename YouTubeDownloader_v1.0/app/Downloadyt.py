import customtkinter as ctk
from tkinter import filedialog, messagebox
import yt_dlp
import threading
import os
from pathlib import Path

# ===== FIND FFMPEG INSTALLATION =====
def find_ffmpeg():
    """Locate FFmpeg binary or use system PATH"""
    # Common FFmpeg locations
    possible_locations = [
        Path.home() / "Downloads" / "ffmpeg_install" / "ffmpeg_bin" / "ffmpeg.exe",
        Path("C:/ffmpeg/ffmpeg.exe"),
        Path("C:/Program Files/ffmpeg/bin/ffmpeg.exe"),
    ]
    
    for ffmpeg_path in possible_locations:
        if ffmpeg_path.exists():
            return str(ffmpeg_path.parent)
    
    # Return None to use system PATH
    return None

FFMPEG_PATH = find_ffmpeg()

# ===== COLOR SCHEME (YouTube Dark Theme) =====
BG_PRIMARY = "#0f0f0f"      # Dark background
BG_SECONDARY = "#181818"    # Slightly lighter background
ACCENT_RED = "#FF0000"      # YouTube red
TEXT_WHITE = "#FFFFFF"      # White text
TEXT_GRAY = "#AAAAAA"       # Gray text
HOVER_RED = "#CC0000"       # Darker red for hover

# ===== YOUTUBE DOWNLOADER APPLICATION =====
class YouTubeDownloaderApp:
    def __init__(self, root):
        self.root = root
        self.root.title("YouTube Downloader")
        self.root.geometry("600x700")
        self.root.resizable(True, True)
        
        # Center window on screen
        self.center_window()
        
        # Configure theme
        ctk.set_appearance_mode("dark")
        
        # Configure main frame
        self.root.configure(fg_color=BG_PRIMARY)
        
        # Variables
        self.download_path = str(Path.home() / "Downloads")
        self.is_downloading = False
        
        # Build UI
        self.build_ui()
    
    def center_window(self):
        """Center the window on the screen"""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f"+{x}+{y}")
    
    def build_ui(self):
        """Build the entire UI"""
        # ===== HEADER =====
        header_frame = ctk.CTkFrame(self.root, fg_color=BG_SECONDARY, height=80)
        header_frame.pack(fill="x", padx=0, pady=0)
        header_frame.pack_propagate(False)
        
        # YouTube-style header with logo and title
        title_label = ctk.CTkLabel(
            header_frame,
            text="▶ YouTube Downloader",
            font=("Arial", 22, "bold"),
            text_color=ACCENT_RED
        )
        title_label.pack(pady=15)
        
        subtitle_label = ctk.CTkLabel(
            header_frame,
            text="Fast & Easy Video Download",
            font=("Arial", 10),
            text_color=TEXT_GRAY
        )
        subtitle_label.pack()
        
        # ===== MAIN CONTENT FRAME =====
        content_frame = ctk.CTkFrame(self.root, fg_color=BG_PRIMARY)
        content_frame.pack(fill="both", expand=True, padx=20, pady=20)
        content_frame.grid_rowconfigure(7, weight=1)  # Spacer row to push content up
        
        # URL Input Section
        url_label = ctk.CTkLabel(
            content_frame,
            text="Video URL",
            font=("Arial", 12, "bold"),
            text_color=TEXT_WHITE
        )
        url_label.pack(anchor="w", pady=(0, 8))
        
        self.url_entry = ctk.CTkEntry(
            content_frame,
            placeholder_text="Paste YouTube URL here...",
            font=("Arial", 11),
            fg_color=BG_SECONDARY,
            border_color=ACCENT_RED,
            border_width=2,
            text_color=TEXT_WHITE
        )
        self.url_entry.pack(fill="x", pady=(0, 20))
        
        # Format Selection Section
        format_label = ctk.CTkLabel(
            content_frame,
            text="Download Format",
            font=("Arial", 12, "bold"),
            text_color=TEXT_WHITE
        )
        format_label.pack(anchor="w", pady=(0, 8))
        
        self.format_var = ctk.StringVar(value="MP4 (Video)")
        self.format_menu = ctk.CTkOptionMenu(
            content_frame,
            values=["MP4 (Video)", "MP3 (Audio)", "Best Quality"],
            variable=self.format_var,
            fg_color=BG_SECONDARY,
            button_color=ACCENT_RED,
            button_hover_color=HOVER_RED,
            font=("Arial", 11),
            text_color=TEXT_WHITE,
            dropdown_font=("Arial", 11)
        )
        self.format_menu.pack(fill="x", pady=(0, 20))
        
        # Video Title Display
        self.title_label = ctk.CTkLabel(
            content_frame,
            text="",
            font=("Arial", 10),
            text_color=TEXT_GRAY,
            wraplength=500
        )
        self.title_label.pack(anchor="w", pady=(0, 15), fill="x", padx=(0, 10))
        
        # Progress Bar Section
        progress_label = ctk.CTkLabel(
            content_frame,
            text="Progress",
            font=("Arial", 10, "bold"),
            text_color=TEXT_WHITE
        )
        progress_label.pack(anchor="w", pady=(0, 5))
        
        self.progress_bar = ctk.CTkProgressBar(
            content_frame,
            fg_color=BG_SECONDARY,
            progress_color=ACCENT_RED,
            height=6
        )
        self.progress_bar.pack(fill="x", pady=(0, 15))
        self.progress_bar.set(0)
        
        # Status Label
        self.status_label = ctk.CTkLabel(
            content_frame,
            text="🟢 Ready",
            font=("Arial", 11, "bold"),
            text_color="#00FF00"
        )
        self.status_label.pack(anchor="w", pady=(0, 20))
        
        # Download Directory Selection
        dir_frame = ctk.CTkFrame(content_frame, fg_color="transparent")
        dir_frame.pack(fill="x", pady=(0, 20))
        
        dir_label = ctk.CTkLabel(
            dir_frame,
            text="Save Location:",
            font=("Arial", 10),
            text_color=TEXT_GRAY
        )
        dir_label.pack(side="left", padx=(0, 10))
        
        self.dir_button = ctk.CTkButton(
            dir_frame,
            text="📁 Browse",
            font=("Arial", 10),
            fg_color=BG_SECONDARY,
            text_color=ACCENT_RED,
            border_color=ACCENT_RED,
            border_width=1,
            hover_color=BG_SECONDARY,
            command=self.choose_directory
        )
        self.dir_button.pack(side="left")
        
        # Download Button
        self.download_button = ctk.CTkButton(
            content_frame,
            text="⬇ DOWNLOAD",
            font=("Arial", 14, "bold"),
            fg_color=ACCENT_RED,
            text_color=TEXT_WHITE,
            hover_color=HOVER_RED,
            height=45,
            corner_radius=8,
            command=self.start_download
        )
        self.download_button.pack(fill="x", pady=(0, 10))
    
    def choose_directory(self):
        """Open file dialog to choose download directory"""
        directory = filedialog.askdirectory(title="Select Download Folder")
        if directory:
            self.download_path = directory
            self.dir_button.configure(text="📁 Browse ✓")
    
    def update_status(self, message, color):
        """Update status label with message and color"""
        self.status_label.configure(text=message, text_color=color)
        self.root.update()
    
    def fetch_video_info(self, url):
        """Fetch video title and duration without downloading"""
        try:
            self.update_status("🔍 Fetching video info...", TEXT_GRAY)
            
            ydl_opts = {
                'quiet': True,
                'no_warnings': True,
            }
            
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=False)
                return info.get('title', 'Unknown Title')
        except Exception as e:
            return None
    
    def start_download(self):
        """Start download in a separate thread"""
        if self.is_downloading:
            messagebox.showwarning("Warning", "Download already in progress!")
            return
        
        url = self.url_entry.get().strip()
        if not url:
            messagebox.showerror("Error", "Please enter a YouTube URL")
            return
        
        # Fetch video info first
        video_title = self.fetch_video_info(url)
        if not video_title:
            self.update_status("❌ Invalid URL or Video Unavailable", "#FF6B6B")
            return
        
        self.title_label.configure(text=f"📹 {video_title}")
        
        # Start download in separate thread
        thread = threading.Thread(target=self.download_video, args=(url,))
        thread.daemon = True
        thread.start()
    
    def download_video(self, url):
        """Download video in separate thread to prevent GUI freezing"""
        self.is_downloading = True
        self.download_button.configure(state="disabled", text="⬇ DOWNLOADING...")
        self.progress_bar.set(0)
        self.update_status("📥 Downloading...", ACCENT_RED)
        
        try:
            format_choice = self.format_var.get()
            
            # Check if FFmpeg is required and available
            if format_choice == "MP3 (Audio)" and not FFMPEG_PATH:
                raise Exception("FFmpeg not found. Install it using: python install_ffmpeg.py")
            # Base yt-dlp options
            base_opts = {
                'quiet': False,
                'no_warnings': False,
                'progress_hooks': [self.progress_hook],
                'outtmpl': os.path.join(self.download_path, '%(title)s.%(ext)s'),
            }
            
            # Add FFmpeg path if found
            if FFMPEG_PATH:
                base_opts['ffmpeg_location'] = FFMPEG_PATH
            
            # Configure yt-dlp options based on format
            if format_choice == "MP3 (Audio)":
                ydl_opts = base_opts.copy()
                ydl_opts.update({
                    'format': 'bestaudio/best',
                    'postprocessors': [{
                        'key': 'FFmpegExtractAudio',
                        'preferredcodec': 'mp3',
                        'preferredquality': '192',
                    }],
                })
            elif format_choice == "Best Quality":
                ydl_opts = base_opts.copy()
                ydl_opts.update({
                    'format': 'bestvideo+bestaudio/best',
                    'merge_output_format': 'mp4',
                })
            else:  # MP4 (Video)
                ydl_opts = base_opts.copy()
                ydl_opts.update({
                    'format': 'best[ext=mp4]/best',
                })
            
            # Download video
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([url])
            
            # Success
            self.progress_bar.set(1.0)
            self.update_status("✅ Download Completed!", "#00FF00")
            messagebox.showinfo(
                "Success",
                f"Video downloaded successfully!\n\nLocation: {self.download_path}"
            )
            
        except Exception as e:
            error_msg = str(e)
            self.update_status(f"❌ Error: {error_msg[:30]}...", "#FF6B6B")
            messagebox.showerror("Download Error", f"Failed to download:\n{error_msg}")
        
        finally:
            self.is_downloading = False
            self.download_button.configure(state="normal", text="⬇ DOWNLOAD")
            self.progress_bar.set(0)
            self.update_status("🟢 Ready", "#00FF00")
    
    def progress_hook(self, d):
        """Update progress bar during download"""
        if d['status'] == 'downloading':
            total = d.get('total_bytes', 1)
            downloaded = d.get('downloaded_bytes', 0)
            if total > 0:
                progress = downloaded / total
                self.progress_bar.set(min(progress, 1.0))
                self.root.update()
        elif d['status'] == 'finished':
            self.progress_bar.set(1.0)
            self.root.update()


# ===== MAIN APPLICATION ENTRY =====
def main():
    """Launch the application"""
    root = ctk.CTk()
    app = YouTubeDownloaderApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()