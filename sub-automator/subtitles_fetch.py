import os
import argparse
from subliminal import download_best_subtitles, save_subtitles, scan_videos
from babelfish import Language


def download_subtitles(directory, lang_code):
    try:
        # Convert user string to a valid Babelfish Language object
        target_lang = Language(lang_code)
    except ValueError:
        print(f"Error: '{lang_code}' is not a valid ISO-639-2 code.")
        return

    languages = {target_lang}
    
    if not os.path.exists(directory):
        print(f"Error: Path not found: {directory}")
        print("Example path: /run/media/user/external_hdd/Movies")
        return

    print(f"Scanning for videos in: {directory}")
    print(f"Target language: {target_lang} ({lang_code})")
    
    videos = scan_videos(directory)
    
    # Filter videos that already have the target language or are in a venv
    videos_to_process = [
        v for v in videos 
        if "venv" not in v.name and target_lang not in v.subtitle_languages
    ]

    total = len(videos_to_process)
    if total == 0:
        print("No new videos require subtitles in this language.")
        return

    print(f"{total} videos were identified for download.")

    for i, v in enumerate(videos_to_process, 1):
        # \r allows the line to update in place for a cleaner progress view
        print(f"[{i}/{total}] Processing: {v.name}...", end="\r")
        
        try:
            # Restricted to opensubtitles for speed
            result = download_best_subtitles([v], languages, providers=['opensubtitles'])
            
            if result[v]:
                save_subtitles(v, result[v])
                print(f"[{i}/{total}] Downloaded: {v.name}               ")
            else:
                print(f"[{i}/{total}] No results: {v.name}                ")
                
        except Exception as e:
            print(f"\nError processing {v.name}: {e}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Jellyfin Subtitle Downloader - Automated fetching using Subliminal."
    )
    
    # Required positional argument
    parser.add_argument(
        "path", 
    )
    
    # Optional argument with a default value
    parser.add_argument(
        "-l", "--lang", 
        default="spa", 
    )

    args = parser.parse_args()
    download_subtitles(args.path, args.lang)