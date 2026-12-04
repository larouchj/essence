# Génère les icônes du site à partir de outils/icone-1024.png : python3 outils/icones.py
from PIL import Image
source = Image.open("outils/icone-1024.png").convert("RGB")
def icone(t):
    return source.resize((t, t), Image.LANCZOS)
for t in (180, 192, 512):
    icone(t).save(f"icone-{t}.png", optimize=True)
# Android découpe l'icône en rond : le dessin est plus petit, avec du blanc autour
masque = Image.new("RGB", (512, 512), "white")
masque.paste(icone(372), (70, 70))
masque.save("icone-masque-512.png", optimize=True)
print("ok")
