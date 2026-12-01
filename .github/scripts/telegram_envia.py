"""Manda a parte pública de cada Log (antes de "## Notas internas") e os prints do mesmo fechamento para o Telegram."""
import glob
import json
import os
import sys
import urllib.request
import uuid

TOKEN = os.environ["TELEGRAM_TOKEN"]
CHAT = os.environ["TELEGRAM_CHAT_ID"]
API = f"https://api.telegram.org/bot{TOKEN}/"
PAGINA = "https://augustusramos.github.io/btc-raicher-logs/"


def post(metodo, campos, arquivo=None):
    if arquivo is None:
        data = json.dumps(campos).encode()
        req = urllib.request.Request(API + metodo, data=data, headers={"Content-Type": "application/json"})
    else:
        limite = uuid.uuid4().hex
        corpo = b""
        for k, v in campos.items():
            corpo += f"--{limite}\r\nContent-Disposition: form-data; name=\"{k}\"\r\n\r\n{v}\r\n".encode()
        nome = os.path.basename(arquivo)
        corpo += f"--{limite}\r\nContent-Disposition: form-data; name=\"photo\"; filename=\"{nome}\"\r\nContent-Type: image/png\r\n\r\n".encode()
        corpo += open(arquivo, "rb").read() + f"\r\n--{limite}--\r\n".encode()
        req = urllib.request.Request(API + metodo, data=corpo, headers={"Content-Type": f"multipart/form-data; boundary={limite}"})
    with urllib.request.urlopen(req, timeout=60) as r:
        resp = json.load(r)
    if not resp.get("ok"):
        raise SystemExit(f"Telegram recusou: {resp.get('description')}")


def partes(texto, limite=3900):
    blocos, atual = [], ""
    for par in texto.split("\n\n"):
        if len(atual) + len(par) + 2 > limite and atual:
            blocos.append(atual)
            atual = ""
        atual += ("\n\n" if atual else "") + par
    if atual:
        blocos.append(atual)
    return blocos


for caminho in sys.argv[1:]:
    texto = open(caminho, encoding="utf-8").read()
    publico = texto.split("## Notas internas")[0].rstrip().rstrip("-").rstrip()
    publico = publico.replace("_Estudo, não recomendação._", "Estudo, não recomendação.")
    nome = os.path.basename(caminho)[:-3]
    data_hora = " ".join(nome.split("_")[:2])
    cabecalho = f"📊 Log {data_hora[:10]} {data_hora[11:13]}:{data_hora[13:15]}\n\n"
    blocos = partes(cabecalho + publico)
    blocos[-1] += f"\n\n🔗 {PAGINA}"
    for b in blocos:
        post("sendMessage", {"chat_id": CHAT, "text": b, "disable_web_page_preview": True})
    prefixo = "_".join(nome.split("_")[:2])
    for img in sorted(glob.glob(f"logs/{prefixo}_*.png")):
        post("sendPhoto", {"chat_id": CHAT, "caption": os.path.basename(img)[:-4]}, img)
    print("enviado:", caminho)
