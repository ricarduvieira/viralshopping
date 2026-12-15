"""Métricas quadro a quadro para detectar artefatos de geração em clipes curtos.

Uso: python -I metricas_artefatos.py <video.mp4> <saida.csv>
Lê o vídeo via ffmpeg em 180x320 (todas as frames) e calcula por frame:
  luma          brilho médio (0-255)            -> flicker
  diff          diferença absoluta média p/ frame anterior -> energia de movimento
  corr          correlação de luminância com frame anterior (1 = igual) -> saltos/morph
  nitidez       variância do laplaciano          -> borrões/derretimento
  prod_area     % da imagem com vermelho do produto
  prod_hue/sat  tom/saturação médios do vermelho -> deriva de cor
  prod_w/h      largura/altura da caixa do produto (fração do quadro) -> mudança de forma
  pele_area     % de pixels com tom de pele      -> mãos entrando/sumindo
"""
import csv
import subprocess
import sys

import numpy as np

W, H = 180, 320


def frames(path):
    cmd = ["ffmpeg", "-loglevel", "error", "-i", path, "-vf", f"scale={W}:{H}",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    n = W * H * 3
    while True:
        buf = p.stdout.read(n)
        if len(buf) < n:
            break
        yield np.frombuffer(buf, np.uint8).reshape(H, W, 3).astype(np.float32) / 255.0


def hsv(rgb):
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    mx, mn = rgb.max(-1), rgb.min(-1)
    d = mx - mn + 1e-6
    h = np.where(mx == r, ((g - b) / d) % 6, np.where(mx == g, (b - r) / d + 2, (r - g) / d + 4)) * 60
    s = np.where(mx > 0, d / (mx + 1e-6), 0)
    return h, s, mx


def lap_var(y):
    k = -4 * y[1:-1, 1:-1] + y[:-2, 1:-1] + y[2:, 1:-1] + y[1:-1, :-2] + y[1:-1, 2:]
    return float(k.var() * 1e4)


def main(path, out):
    rows, prev = [], None
    for i, f in enumerate(frames(path)):
        y = 0.299 * f[..., 0] + 0.587 * f[..., 1] + 0.114 * f[..., 2]
        h, s, v = hsv(f)
        red = ((h < 15) | (h > 340)) & (s > 0.45) & (v > 0.2)
        skin = (h > 5) & (h < 40) & (s > 0.12) & (s < 0.55) & (v > 0.45) & ~red
        row = {"frame": i, "t": round(i / 24, 3), "luma": round(float(y.mean()) * 255, 2),
               "nitidez": round(lap_var(y), 2),
               "prod_area": round(float(red.mean()) * 100, 2),
               "pele_area": round(float(skin.mean()) * 100, 2)}
        if red.sum() > 50:
            ys, xs = np.nonzero(red)
            hh = np.where(h[red] > 180, h[red] - 360, h[red])
            row.update(prod_hue=round(float(hh.mean()), 2), prod_sat=round(float(s[red].mean()), 3),
                       prod_w=round((np.percentile(xs, 98) - np.percentile(xs, 2)) / W, 3),
                       prod_h=round((np.percentile(ys, 98) - np.percentile(ys, 2)) / H, 3))
        if prev is not None:
            row["diff"] = round(float(np.abs(y - prev).mean()) * 255, 3)
            a, b = y - y.mean(), prev - prev.mean()
            row["corr"] = round(float((a * b).sum() / (np.sqrt((a * a).sum() * (b * b).sum()) + 1e-9)), 4)
        prev = y
        rows.append(row)
    keys = ["frame", "t", "luma", "diff", "corr", "nitidez", "prod_area", "prod_hue", "prod_sat",
            "prod_w", "prod_h", "pele_area"]
    with open(out, "w", newline="") as fh:
        w = csv.DictWriter(fh, keys)
        w.writeheader()
        w.writerows(rows)
    print(out, len(rows), "frames")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
