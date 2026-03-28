# METABUILDER
Since Windows Media Player (legacy) no longer adds metadata to songs, here is a tool to write metedata on the music files.
## Usage
You can either install Metabuilder on your Linux/Mac system or run it with python directly.
### Installation
_Requires pipx_
```bash
cd executable
pipx install .
```
### Python
_Requires Python 3.10+, pip_
Install packages before running (a virtual environment is recommended: `python -m venv .`):
```bash
pip install -r requirements.txt
```
Edit the last line of the code according to your search terms and music album folder and run:
```bash
python metabuilder.py
```
### Arguments
The program takes exactly three positional arguments:
```
"album name" "artist name" "path/to/album/folder/in/your/computer"
```
Example of usage:
```bash
metabuilder "Harmony from Discord" "QWER" "MyCDMusic/QWER/HarmonyFromDiscord"
```
## Notes
Works well with VLC media player. Windows Media Player also reads metadata excepts for album cover (you can set it manually by copying the image from the web, right click on the album and select "Paste album art"). Known issue: Hangeul (Korean written characters) is not supported on Windows Properties window and Windows Media Player, but it is displayed correctly on VLC.