import os
from PIL import Image


def bulk_resize(src_dir, out_dir, size=(300, 300)):
    os.makedirs(out_dir, exist_ok=True)
    done = 0
    for name in os.listdir(src_dir):
        if name.lower().endswith((".jpg", ".jpeg", ".png")):
            img = Image.open(os.path.join(src_dir, name))
            img.thumbnail(size)
            img.save(os.path.join(out_dir, name))
            done += 1
    return done