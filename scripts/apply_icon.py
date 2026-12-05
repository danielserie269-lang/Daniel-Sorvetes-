"""Gera os icones do launcher Android (mipmap) a partir do icone base.
Uso: python3 scripts/apply_icon.py
Le resources/icon-512.png.b64, gera resources/icon.png (1024) e os PNGs
ic_launcher, ic_launcher_round, ic_launcher_foreground e
ic_launcher_background em android/app/src/main/res/mipmap-*/.
O icone base ja tem os cantos brancos preenchidos com o fundo escuro
do app (#181923), para o launcher nao mostrar cantos brancos.
"""
import base64
import io
import os
from PIL import Image

DARK = (24, 25, 35)
RES = 'android/app/src/main/res'


def main():
    raw = base64.b64decode(open('resources/icon-512.png.b64').read())
    im = Image.open(io.BytesIO(raw)).convert('RGB')
    if im.size != (512, 512):
        im = im.resize((512, 512), Image.LANCZOS)
    im.resize((1024, 1024), Image.LANCZOS).save('resources/icon.png')
    launcher = {'mipmap-mdpi': 48, 'mipmap-hdpi': 72, 'mipmap-xhdpi': 96,
                'mipmap-xxhdpi': 144, 'mipmap-xxxhdpi': 192}
    foreground = {'mipmap-mdpi': 108, 'mipmap-hdpi': 162, 'mipmap-xhdpi': 216,
                  'mipmap-xxhdpi': 324, 'mipmap-xxxhdpi': 432}
    for dname, size in launcher.items():
        os.makedirs(os.path.join(RES, dname), exist_ok=True)
        icon = im.resize((size, size), Image.LANCZOS)
        icon.save(os.path.join(RES, dname, 'ic_launcher.png'))
        icon.save(os.path.join(RES, dname, 'ic_launcher_round.png'))
    for dname, size in foreground.items():
        os.makedirs(os.path.join(RES, dname), exist_ok=True)
        im.resize((size, size), Image.LANCZOS).save(
            os.path.join(RES, dname, 'ic_launcher_foreground.png'))
        Image.new('RGB', (size, size), DARK).save(
            os.path.join(RES, dname, 'ic_launcher_background.png'))
    print('Icones do launcher gerados em ' + RES)


if __name__ == '__main__':
    main()
