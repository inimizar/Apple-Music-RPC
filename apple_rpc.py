import asyncio
import json
import time
import urllib.parse
import urllib.request

from pypresence import AioPresence, ActivityType
from winrt.windows.media.control import (
    GlobalSystemMediaTransportControlsSessionManager as MediaManager,
    GlobalSystemMediaTransportControlsSessionPlaybackStatus as PlaybackStatus,
)

CLIENT_ID = "PUT YOUR DISCORD APP ID HERE"
POLL_SECONDS = 5

_cache = {}


def buscar_info(titulo: str, artista: str):
    """Devolve (url_da_capa, link_da_musica) usando a API pública do iTunes."""
    chave = (titulo, artista)
    if chave in _cache:
        return _cache[chave]

    termo = urllib.parse.quote(f"{artista} {titulo}")
    capa = None
    link = f"https://music.apple.com/search?term={termo}"  # reserva
    try:
        with urllib.request.urlopen(
            f"https://itunes.apple.com/search?term={termo}&entity=song&limit=1",
            timeout=5,
        ) as r:
            dados = json.load(r)
        if dados["results"]:
            res = dados["results"][0]
            capa = res["artworkUrl100"].replace("100x100", "512x512")
            link = res.get("trackViewUrl", link)
    except Exception:
        pass

    _cache[chave] = (capa, link)
    return capa, link


async def sessao_apple_music():
    mgr = await MediaManager.request_async()
    for s in mgr.get_sessions():
        if "apple" in s.source_app_user_model_id.lower():
            return s
    return None


async def main():
    while True:
        try:
            rpc = AioPresence(CLIENT_ID)
            await rpc.connect()
            break
        except Exception:
            await asyncio.sleep(10)

    print("Rodando no discord, macakito.")
    ultimo = None

    while True:
        estado = None
        pos = 0
        s = await sessao_apple_music()

        if s and s.get_playback_info().playback_status == PlaybackStatus.PLAYING:
            info = await s.try_get_media_properties_async()
            tl = s.get_timeline_properties()
            estado = (
                info.title,
                info.artist,
                info.album_title,
                tl.end_time.total_seconds(),
            )
            pos = tl.position.total_seconds()

        if estado != ultimo:
            if estado:
                titulo, artista, album, dur = estado
                agora = time.time()
                capa, link = await asyncio.to_thread(buscar_info, titulo, artista)
                kwargs = dict(
                    activity_type=ActivityType.LISTENING,
                    details=titulo[:128],
                    state=(artista or "Artista desconhecido")[:128],
                    large_text=(album or titulo)[:128],
                    start=int(agora - pos),
                    buttons=[{"label": "Ouvir no Apple Music", "url": link}],
                )
                if dur > 0:
                    kwargs["end"] = int(agora - pos + dur)
                if capa:
                    kwargs["large_image"] = capa
                await rpc.update(**kwargs)
                print(f"Tocando: {titulo} - {artista}")
            else:
                await rpc.clear()
                print("Nada tocando.")
            ultimo = estado

        await asyncio.sleep(POLL_SECONDS)


if __name__ == "__main__":
    asyncio.run(main())