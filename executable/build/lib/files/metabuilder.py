import discogs_client
import requests
import os
import taglib
import re

client = discogs_client.Client("Test/0.1")

def get_metadata(album_name: str, artist: str, album_folder: str):
    res = client.search(album_name, artist=artist, type="release")
    print(res.page(1)[0].images[0]['uri'])

    iurl = requests.get(res.page(1)[0].images[0]['uri'], stream=True, allow_redirects=True, headers={
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36"
    })
    print(iurl)
    with open("pic.jpeg", "wb+") as f:
        for c in iurl:
            f.write(c)

    print(res.page(1)[0].title, res.page(1)[0].year, res.page(1)[0].artists[0].name)
    artist_name = res.page(1)[0].artists[0].name
    regex = re.findall(r" [(][0-9]*[)]", res.page(1)[0].artists[0].name)
    if len(regex) > 0:
        artist_name = artist_name.replace(regex[0], "")
    print(res.page(1)[0].tracklist)

    songlist = list(sorted(os.listdir(album_folder)))
    for t in res.page(1)[0].tracklist:
        print(t.title, t.data)
        i = int(t.data['position'])-1
        save_metadata(
            f"{album_folder}/{songlist[i]}",
            album=res.page(1)[0].title,
            artist=artist_name,
            title=t.title,
            date=str(res.page(1)[0].year),
            picture="pic.jpeg"
        )
    os.remove("pic.jpeg")

def save_metadata(filename: str, album: str, artist: str, title: str, date: str, picture: str):
    f = taglib.File(filename)
    f.tags["ALBUM"] = [album]
    f.tags["ARTIST"] = [artist]
    f.tags["TITLE"] = [title]
    f.tags["DATE"] = [date]
    with open(picture, "rb") as img:
        f.pictures = [taglib.Picture(data=img.read(), mime_type="image/jpeg", picture_type="Front Cover")]
    f.save()

if __name__ == "__main__":
    get_metadata("Harmony from Discord", "QWER", "HfD")