import os, sys; AKAR = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "..")); os.chdir(AKAR); sys.path.insert(0, AKAR)
os.environ["SDL_VIDEODRIVER"] = "dummy"
import pygame; pygame.init()
import kanvas as gfx
print("pygame", pygame.version.ver, "SDL", pygame.get_sdl_version(), "SDL_ttf", pygame.font.get_sdl_ttf_version() if hasattr(pygame.font, "get_sdl_ttf_version") else "?")
f = gfx.HurufSkala("assets/fonts/AtkinsonHyperlegible-Bold.ttf", 22)
for ch in ["A", "é", "ñ", "Ä", "中", "ض", "❤", "☃", "́", "​", " ", "😀", "€", "©", "ß", "Ω", "й"]:
    print(f"  U+{ord(ch):04X} {ch!r:8} punya_huruf={f.punya_huruf(ch)}  metrics={f.f.metrics(ch)}")
# apakah event dengan nomor mentah SDL bisa dibuat/diproses?
e = pygame.event.Event(0x103); print("Event(0x103) ->", e.type, pygame.event.event_name(0x103))
pygame.event.post(pygame.event.Event(0x106)); print("post/get 0x106 ->", [ev.type for ev in pygame.event.get()])
