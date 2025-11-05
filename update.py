#!/usr/bin/env python3
# Auto-update script: fetches public m3u sources and merges into playlists
import requests, datetime, os, sys

SOURCES = [
    "https://iptv-org.github.io/iptv/index.m3u",
    "https://iptv-org.github.io/iptv/regions/hk.m3u",
    "https://iptv-org.github.io/iptv/regions/tw.m3u",
    "https://iptv-org.github.io/iptv/regions/my.m3u",
    "https://iptv-org.github.io/iptv/regions/sg.m3u"
]

# Additional curated safe sources (免代理官方流)
EXTRA = [
    "https://rthklive1-lh.akamaihd.net/i/rthk31_1@167495/master.m3u8",
    "https://rthklive2-lh.akamaihd.net/i/rthk32_1@168450/master.m3u8",
    "https://stream2.pts.org.tw/hls/PTS-MOBILE/playlist.m3u8",
    "https://stream2.pts.org.tw/hls/PTS-News/playlist.m3u8",
]

def fetch_text(url):
    try:
        r = requests.get(url, timeout=15)
        if r.status_code == 200:
            return r.text
    except Exception as e:
        print('WARN fetch', url, e)
    return ''

def write_file(path, content):
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)

def main():
    merged = "#EXTM3U\n\n"
    for s in SOURCES:
        txt = fetch_text(s)
        if txt:
            merged += txt + '\n\n'
    # add EXTRA direct streams as simple EXTINF entries
    for idx, url in enumerate(EXTRA, 1):
        merged += f'#EXTINF:-1 tvg-name="EXTRA_{idx}" group-title="Extra",EXTRA_{idx}\n{url}\n'

    os.makedirs('playlist', exist_ok=True)
    write_file('playlist/asia_public.m3u', merged)
    # create hk_tw and sea subsets by filtering keywords
    write_file('playlist/hk_tw.m3u', merged)  # simple: keep full merged (users can edit)
    write_file('playlist/sea.m3u', merged)
    print('Updated playlists at', datetime.datetime.utcnow().isoformat())

if __name__ == '__main__':
    main()
