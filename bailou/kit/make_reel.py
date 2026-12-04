#!/usr/bin/env python3
"""Monta um reel 9:16 do Bailou a partir da gravação de gameplay + narração.

Uso:  python3 make_reel.py roteiro.json
roteiro.json:
{
  "narracao": "n1.mp3",            # MP3 da ElevenLabs; null = sem voz (só som do jogo)
  "saida": "reel1.mp4",
  "frases": [                       # uma por frase falada, NA MESMA ORDEM da narração
    {"fala": "Quem aí lembra da lan house lotada?", "tela": "Quem aí lembra da *lan house* lotada?", "clip": 136.0},
    ...
    {"fala": "Entra na pista: bailou ponto site.", "tela": "CTA", "clip": 2.0}   # a última é sempre CTA
  ]
}
- "tela": legenda (até ~9 palavras). *palavra* fica verde-menta. Pontuação vai DENTRO dos asteriscos: "*tempo?*".
- "clip": segundo da gravação onde a cena começa (veja LEIAME.md). O script ajusta se cair em trecho proibido.
- A duração de cada cena sai das pausas da narração; o vídeo dura narração + 1,4 s.
- "cortes" (opcional, no topo do JSON): lista com o fim de cada frase menos a última, em segundos do áudio
  (meio da pausa entre a última palavra de uma frase e a primeira da seguinte, pelos "words" da ElevenLabs).
  Use quando a detecção automática cortar no meio de uma frase.
"""
import json, os, re, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont

KIT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(KIT, "gameplay.mp4")          # já recortada: 1080x586, 156,8 s
BOLD = os.path.join(KIT, "fonts", "Anton-Regular.ttf")
DM = os.path.join(KIT, "fonts", "DMSans.ttf")
W, H, FG_H, FG_Y = 1080, 1920, 586, 690
MINT, WHITE = (92, 242, 194), (255, 255, 255)
# trechos liberados da gravação (início, fim). Fora deles: lista de músicas com nomes de artistas (98,4–103,9),
# popups do Windows (117,8–121,2 e 125,6–129,2) e transição sem conteúdo (47,8–50).
OK = [(0.5, 47.8), (50.0, 98.3), (104.0, 117.8), (121.2, 125.5), (129.4, 156.5)]


def run(cmd):
    subprocess.run(cmd, check=True)


def dur(f):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).decode())


def safe_clip(start, d):
    for a, b in OK:
        if a <= start and start + d <= b:
            return start
    best = None
    for a, b in OK:
        if b - a < d:
            continue
        s = min(max(start, a), b - d)
        if best is None or abs(s - start) < abs(best - start):
            best = s
    if best is None:
        raise SystemExit(f"cena de {d:.1f}s longa demais para qualquer trecho liberado")
    print(f"  aviso: clip {start} ajustado para {best:.2f} (trecho proibido)")
    return round(best, 2)


def silences(mp3):
    out = subprocess.run(["ffmpeg", "-i", mp3, "-af", "silencedetect=noise=-30dB:d=0.15", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", out)]
    en = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", out)]
    return [((s + e) / 2) for s, e in zip(st, en)]


def boundaries(mp3, falas):
    D = dur(mp3)
    mids = [m for m in silences(mp3) if 0.4 < m < D - 0.3]
    lens = [max(1, len(f)) for f in falas]
    tot, acc, out, prev = sum(lens), 0, [], 0.0
    for L in lens[:-1]:
        acc += L
        exp = D * acc / tot
        cands = [m for m in mids if m > prev + 0.8 and abs(m - exp) <= 1.6]
        b = min(cands, key=lambda m: abs(m - exp)) if cands else max(exp, prev + 0.8)
        out.append(b)
        prev = b
    return D, out


def tokens(text):
    return [(w, i % 2 == 1) for i, part in enumerate(text.split("*")) for w in part.split()]


def wrap(d, toks, font, maxw):
    lines, cur = [], []
    for t in toks:
        trial = " ".join(w for w, _ in cur + [t])
        if cur and d.textlength(trial, font=font) > maxw:
            lines.append(cur)
            cur = [t]
        else:
            cur.append(t)
    if cur:
        lines.append(cur)
    return lines


def draw_rich(d, text, font, y, lh):
    lines = wrap(d, tokens(text), font, 960)
    for li, line in enumerate(lines):
        x = (W - d.textlength(" ".join(w for w, _ in line), font=font)) / 2
        for w, hl in line:
            d.text((x + 4, y + li * lh + 4), w, font=font, fill=(0, 0, 0, 170))
            d.text((x, y + li * lh), w, font=font, fill=MINT if hl else WHITE)
            x += d.textlength(w + " ", font=font)
    return len(lines)


def pill(d, y, text, font):
    tw = d.textlength(text, font=font)
    d.rounded_rectangle((W / 2 - tw / 2 - 34, y, W / 2 + tw / 2 + 34, y + 84), radius=42, fill=(10, 30, 28, 230), outline=MINT, width=4)
    d.text((W / 2 - tw / 2, y + 12), text, font=font, fill=MINT)


def dmfont(size):
    f = ImageFont.truetype(DM, size)
    try:
        f.set_variation_by_name("Bold")
    except Exception:
        pass
    return f


def overlay(path, text):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if text.strip().upper() == "CTA":
        d.rectangle((0, 0, W, H), fill=(0, 0, 0, 120))
        draw_rich(d, "Entre na *pista*", ImageFont.truetype(BOLD, 150), 420, 170)
        pill(d, 1420, "bailou.site", dmfont(64))
        f3 = dmfont(44)
        t = "Seu ritmo. Seu estilo. Sua conexão."
        d.text(((W - d.textlength(t, font=f3)) / 2, 1560), t, font=f3, fill=WHITE)
    else:
        size = 96
        while True:
            f = ImageFont.truetype(BOLD, size)
            n = len(wrap(d, tokens(text), f, 960))
            if n <= 4 or size <= 72:
                break
            size -= 6
        lh = int(size * 1.17)
        draw_rich(d, text, f, 120 + (530 - n * lh) / 2, lh)
        pill(d, 1420, "bailou.site", dmfont(52))
    im.save(path)


def main():
    spec = json.load(open(sys.argv[1]))
    frases = spec["frases"]
    assert frases[-1]["tela"].strip().upper() == "CTA", "a última frase precisa ser CTA"
    narr = spec.get("narracao")
    if narr:
        if spec.get("cortes"):  # opcional: fins de frase (s do áudio), p.ex. dos timestamps de palavras da ElevenLabs
            D, bs = dur(narr), [float(x) for x in spec["cortes"]]
            assert len(bs) == len(frases) - 1, "cortes precisa ter (número de frases − 1) valores"
        else:
            D, bs = boundaries(narr, [f["fala"] for f in frases])
        total = D + 1.4
        cuts = [0.0] + [b + 0.15 for b in bs] + [total]
        game_vol = 0.10
    else:  # sem voz: tempo fixo por frase, som do jogo mais alto
        ds = [max(2.6, min(4.2, 0.07 * len(f["tela"]) + 1.2)) for f in frases[:-1]] + [3.5]
        cuts = [0.0]
        for x in ds:
            cuts.append(cuts[-1] + x)
        game_vol = 0.85
    tmp = tempfile.mkdtemp(prefix="bailou_")
    parts = []
    for i, fr in enumerate(frases):
        d = round(cuts[i + 1] - cuts[i], 3)
        ss = safe_clip(float(fr["clip"]), d)
        ov = os.path.join(tmp, f"ov{i}.png")
        overlay(ov, fr["tela"])
        p = os.path.join(tmp, f"s{i}.mp4")
        fc = (f"[0:v]split=2[a][b];[a]scale=-2:{H},crop={W}:{H},boxblur=28:2,eq=brightness=-0.22:saturation=1.2[bg];"
              f"[bg][b]overlay=0:{FG_Y}[v1];[v1][1:v]overlay=0:0,fps=30,format=yuv420p[v];[0:a]aresample=48000,volume={game_vol}[a0]")
        run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(d), "-i", SRC, "-loop", "1", "-t", str(d), "-i", ov,
             "-filter_complex", fc, "-map", "[v]", "-map", "[a0]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
             "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-ac", "2", "-t", str(d), p])
        parts.append(p)
        print(f"  cena {i}: {d:.2f}s desde {ss} — {fr['tela']}")
    lst = os.path.join(tmp, "list.txt")
    with open(lst, "w") as fh:
        fh.writelines(f"file '{p}'\n" for p in parts)
    body = os.path.join(tmp, "body.mp4")
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", body])
    out = spec["saida"]
    if narr:
        run(["ffmpeg", "-v", "error", "-y", "-i", body, "-i", narr, "-filter_complex",
             "[1:a]aresample=48000,adelay=150|150,volume=1.25[n];[0:a][n]amix=inputs=2:duration=first:dropout_transition=0:normalize=0[a]",
             "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", out])
    else:
        run(["ffmpeg", "-v", "error", "-y", "-i", body, "-c", "copy", "-movflags", "+faststart", out])
    # folha de conferência: 1 quadro por cena
    sheet = os.path.splitext(out)[0] + "_conferir.jpg"
    thumbs = []
    for i in range(len(frases)):
        t = (cuts[i] + cuts[i + 1]) / 2
        j = os.path.join(tmp, f"t{i}.jpg")
        run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", out, "-frames:v", "1", "-vf", "scale=216:-1", j])
        thumbs.append(Image.open(j))
    c = Image.new("RGB", (216 * len(thumbs), thumbs[0].height))
    for i, im in enumerate(thumbs):
        c.paste(im, (216 * i, 0))
    c.save(sheet, quality=80)
    print(f"ok {out} ({dur(out):.1f}s) — confira {sheet}")


if __name__ == "__main__":
    main()
