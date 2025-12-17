import os
import argparse
from subliminal import download_best_subtitles, save_subtitles, scan_videos
from babelfish import Language


def download_subtitles(directory, lang_code):
    try:
        target_lang = Language(lang_code)
    except ValueError:
        print(f"Error: '{lang_code}' is not a valid ISO-639-2 code.")
        return

    languages = {target_lang}
    und = Language('und') 
    if not os.path.exists(directory):
        print(f"Error: Path not found: {directory}")
        return

    print(f"Scanning directory: {directory}")
    videos = scan_videos(directory)
    
    videos_to_process = []
    for v in videos:
        if "venv" in v.name:
            continue
            
        has_target = target_lang in v.subtitle_languages
        has_und = und in v.subtitle_languages
        
        if has_target or has_und:
            print(f"Subtítulo en idioma ya encontrado para: {v.name}")
            continue
            
        videos_to_process.append(v)

    total = len(videos_to_process)
    if total == 0:
        print("No new videos require subtitles.")
        return

    print(f"\n{total} videos identified. New subtitles will follow the video filename.")

    for i, v in enumerate(videos_to_process, 1):
        print(f"[{i}/{total}] Processing: {v.name}...", end="\r")
        
        try:
            result = download_best_subtitles([v], languages, providers=['opensubtitles'])
            
            if result[v]:
                save_subtitles(v, result[v])
                print(f"[{i}/{total}] Downloaded: {v.name}               ")
            else:
                print(f"[{i}/{total}] No results for: {v.name}                ")
                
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