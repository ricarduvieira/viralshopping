"""Detecta movimento em "reverso" (ping-pong): a ação vai até um ponto e volta pelo mesmo caminho.

Uso: python -I detectar_reverso.py clipe.mp4 [inicio_s fim_s]
Para cada pivô c, compara o quadro c-d com o c+d (espelho no tempo) e com c-d vs c+d+1s (controle).
Alerta (não veredito; vaivém intencional, como alisar o tecido, também dispara): simetria média >= 0,7 E média (espelho - controle) >= 0,3.
Validado no piloto: clipe 05 (blusa "virando" na janela) -> pivô 4,42 s, par 3,92<->4,92 s = 0,805 vs 0,095.
"""
import subprocess
import sys

import numpy as np

W, H, FPS = 90, 160, 24


def load(path):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path, "-vf",
                          f"scale={W}:{H},format=gray", "-f", "rawvideo", "-"],
                         capture_output=True, check=True).stdout
    g = np.frombuffer(raw, np.uint8).reshape(-1, W * H).astype(np.float32)
    g -= g.mean(1, keepdims=True)
    g /= np.linalg.norm(g, axis=1, keepdims=True) + 1e-9
    return g


def main():
    path = sys.argv[1]
    g = load(path)
    n = len(g)
    c_ini = int(float(sys.argv[2]) * FPS) if len(sys.argv) > 3 else FPS
    c_fim = int(float(sys.argv[3]) * FPS) if len(sys.argv) > 3 else n - FPS
    best = None
    for c in range(c_ini, c_fim):
        ds = [d for d in range(6, 37) if c - d >= 0 and c + d < n]
        if len(ds) < 12:
            continue
        sym = float(np.mean([g[c - d] @ g[c + d] for d in ds]))
        gap = float(np.mean([g[c - d] @ g[c + d] - g[c - d] @ g[min(n - 1, c + d + FPS)] for d in ds]))
        if best is None or gap > best[2]:
            best = (c, sym, gap)
    c, sym, gap = best
    veredito = "ALERTA: movimento espelhado, conferir na folha" if sym >= 0.7 and gap >= 0.3 else "sem reverso"
    print(f"{path}: pivô {c / FPS:.2f}s | simetria {sym:.3f} | margem sobre controle {gap:.3f} -> {veredito}")


if __name__ == "__main__":
    main()
