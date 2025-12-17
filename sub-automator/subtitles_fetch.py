import os
from subliminal import download_best_subtitles, save_subtitles, scan_videos
from babelfish import Language

def download_subtitles(directory):
    # You can change it for any language you like
    languages = {Language('spa')} 
    
    print(f"Scanning for videos: {directory}...")
    videos = scan_videos(directory)
    
    videos_to_process = []
    for v in videos:
        if "venv" in v.name:
            continue
        if esp in v.subtitle_languages:
            continue
        videos_to_process.append(v)

    total = len(videos_to_process)
    if total == 0:
        print("There is no new videos to process")
        return

    print(f"{total} videos were found to download")

    for i, v in enumerate(videos_to_process, 1):
        print(f"[{i}/{total}] Procesando: {v.name}...", end="\r")
        
        try:
            # download_best_subtitles asks for a list
            # for faster results i only search in opensubtitles, but you can change it for any supplier you like
            result = download_best_subtitles([v], languages, providers=['opensubtitles'])
            
            if result[v]:
                save_subtitles(v, result[v])
                print(f"[{i}/{total}] Subtitle download for: {v.name}          ")
            else:
                print(f"[{i}/{total}] No results found for: {v.name}       ")
                
        except Exception as e:
            print(f"\nError when downloading subtitles for {v.name}: {e}")

if __name__ == "__main__":
    path = "/run/media/nacho/hdd1tb/jellyfin/Movies"
    
    if os.path.exists(path):
        download_subtitles(path)
    else:
        print(f"Error: Path not found: {path}")