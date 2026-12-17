# Sub Automator

Python script to automatically download Spanish subtitles for your movie collection, optimized for Jellyfin media servers.

## Features
- Smart Search: Uses the Subliminal library to search by file hash in order to get automated synchronization.
- Specifically configured to use OpenSubtitles.
- Skips videos which already has subtitles downloaded.
- Automatically ignores 'venv' directories within the search path to avoid scanning non-media files.

## Requirements
- Python 3.8 or higher.
- Subliminal library.
- Babelfish library.


## Installation

1. Clone the repository.
2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate 
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
4. Run the script from the terminal (watch below for configuration):
   ```bash
   python subtitles_fetch.py path -l lang
## Configuration

This script is configured via command-line arguments.

### Parameters

*   **Path (Positional)**: The first argument must be the absolute path to the directory containing your video files.
*   **Language (`-l`, `--lang`)**: Specifies the ISO-639-2 language code for the subtitles. If omitted, the script defaults to `spa` (Spanish).

* **Example**:
```bash
python3 subtitles_fetch.py home/media/movies -l deu
```
### Path Examples by Operating System

When providing the directory path to the script, ensure you use the correct syntax for your operating system:

* **Linux / macOS**: Uses forward slashes (`/`).
  * Example: `/home/user/Movies`
  * External Drive Example: `/run/media/user/hdd/Movies`
* **Windows**: Uses backslashes (`\`).
  * Example: `C:\Users\User\Videos\Movies`
  * External Drive Example: `D:\Media\Movies`

**Important Note on Spaces**: 
If your folder name contains spaces, you must wrap the entire path in double quotes to prevent the terminal from misinterpreting the argument:
* Correct: `python subtitles_fetch.py "/home/user/My Movies"`
* Incorrect: `python subtitles_fetch.py /home/user/My Movies`

### Reference Language Codes

The following table provides common ISO-639-2 codes used by the `babelfish` library:

| Language   | ISO Code |
| :---       | :---     |
| Spanish    | spa      |
| English    | eng      |
| Portuguese | por      |
| French     | fra      |
| German     | deu      |
| Japanese   | jpn      |

For a complete list of supported providers or advanced settings, refer to the `subliminal` documentation.

## Listar solo lo que falta (`faltan_subs.py`)

Consulta la API de Jellyfin y lista las películas que necesitan subtítulo en español. Salta las que ya tienen uno (embebido o externo) y las que tienen el audio principal en español, que toma como idioma original.

```bash
python3 faltan_subs.py http://HOST:8096 USUARIO CONTRASEÑA > faltan.txt
```

Imprime una ruta de archivo por línea, tal como la ve Jellyfin (en Docker puede diferir de la ruta del host), y un resumen en stderr. Después se pasa cada carpeta a `subtitles_fetch.py`. Las películas sin información de idioma de audio se incluyen igual.
