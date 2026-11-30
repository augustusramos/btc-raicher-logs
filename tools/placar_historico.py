"""Placar histórico: confere as afirmações do Dollynho (ACIMA/ABAIXO das médias e da Média do RSI)
contra os nossos dados no fechamento correspondente, para todos os posts desde dez/2025.

Uso: python tools/placar_historico.py <343m.csv.gz> <686m.csv.gz> <1D.csv.gz> [343m_recente.csv.gz] [686m_recente.csv.gz]
Saída: calibracao/placar_historico.csv e resumo no stdout.
"""
import json, re, sys, datetime as dt
import pandas as pd
sys.path.insert(0, ".")
from raicher import indicators as ind

cfg = json.load(open("raicher/config.json"))


def load(paths):
    dfs = []
    for p in paths:
        d = pd.read_csv(p)
        tc = d.columns[0]
        d[tc] = pd.to_datetime(d[tc], utc=True)
        dfs.append(d.set_index(tc)[["open", "high", "low", "close"]])
    df = pd.concat(dfs)
    df = df[~df.index.duplicated(keep="last")].sort_index()
    return df


def prep(df):
    df = ind.add_all(df, cfg)
    nxt = df.index.to_series().shift(-1)
    df["fecha"] = nxt
    return df


def tf_of(text):
    h = text.strip(" /\n")[:30].upper()
    if h.startswith("686 E 343"):
        return None
    if h.startswith("343"):
        return "343m"
    if h.startswith("686"):
        return "686m"
    if h.startswith("DIÁRIO") or h.startswith("DIARIO"):
        return "1D"
    return None


PAT_MA = re.compile(r"(ACIMA|ABAIXO)\s+d[aeo]s?\s+((?:E?MA\d+)(?:\s*/\s*E?MA\d+)*)", re.I)
PAT_RSI = re.compile(r"(ACIMA|ABAIXO)\s+da\s+M[ée]dia\s+(?:no|do)\s+RSI", re.I)


COND = re.compile(r"precis|queremos|quero|\bse\b|caso|entrada|apenas|para tanto|esperamos|aguard|poss[ií]vel|alvo|stop|\?", re.I)


def claims(text):
    out = []
    for frase in re.split(r"[;\n]| / |\. ", text):
        if COND.search(frase):  # frases condicionais/planos não são leitura do fechamento
            continue
        for lado, grupo in PAT_MA.findall(frase):
            for m in re.findall(r"E?MA\d+", grupo, re.I):
                out.append((lado.upper(), m.lower()))
        for lado in PAT_RSI.findall(frase):
            out.append((lado.upper(), "rsi_ma"))
    return out


def main():
    a = sys.argv[1:]
    dados = {"343m": prep(load([a[0]] + a[3:4])), "686m": prep(load([a[1]] + a[4:5])), "1D": prep(load([a[2]]))}
    dados["1D"]["fecha"] = dados["1D"].index + pd.Timedelta(days=1)
    posts = json.load(open("calibracao/historico/dollynho_posts.json"))
    rows = []
    for pid, ts, text, *_ in posts:
        t = pd.Timestamp(ts, unit="ms", tz="UTC")
        h = text.strip(" /\n")[:30].upper()
        if h.startswith("686 E 343"):
            # post misto: trecho antes da 1ª menção ao 343 (depois do cabeçalho) = 686; depois = 343
            corpo = text.strip(" /\n")[9:]
            m = re.search(r"\b343\b", corpo)
            partes = [("686m", corpo[:m.start()] if m else corpo)] + ([("343m", corpo[m.start():])] if m else [])
        else:
            tf = tf_of(text)
            if not tf:
                continue
            partes = [(tf, text)]
        for tf, trecho in partes:
            rows += avaliar(pid, t, tf, trecho, dados)
    finalizar(rows)


def avaliar(pid, t, tf, text, dados):
    rows = []
    if True:
        df = dados[tf]
        fechados = df[df["fecha"] <= t]
        if fechados.empty or (t - fechados["fecha"].iloc[-1]) > pd.Timedelta(hours=6):
            return rows
        bar = fechados.iloc[-1]
        for lado, col in claims(text):
            if col == "rsi_ma":
                a_, b_ = bar["rsi"], bar["rsi_ma"]
            else:
                if col not in df or pd.isna(bar.get(col)):
                    continue
                a_, b_ = bar["close"], bar[col]
            nosso = "ACIMA" if a_ > b_ else "ABAIXO"
            rows.append({"post": pid, "data": t.tz_convert("America/Sao_Paulo").strftime("%Y-%m-%d %H:%M"),
                         "tf": tf, "item": col, "dele": lado, "nosso": nosso, "igual": lado == nosso,
                         "dist_pct": round((a_ / b_ - 1) * 100, 3) if col != "rsi_ma" else round(a_ - b_, 2)})
    return rows


def finalizar(rows):
    r = pd.DataFrame(rows)
    r.to_csv("calibracao/placar_historico.csv", index=False)
    print("posts conferidos:", r["post"].nunique(), "afirmações:", len(r), "iguais: %.1f%%" % (r["igual"].mean() * 100))
    print(r.groupby("tf")["igual"].agg(["count", "mean"]).round(3))
    r["mes"] = r["data"].str[:7]
    print(r.groupby("mes")["igual"].agg(["count", "mean"]).round(3))
    dif = r[~r["igual"]]
    print("divergências com distância > 0,3%:", int((dif["dist_pct"].abs() > 0.3).sum()), "de", len(dif))


if __name__ == "__main__":
    main()
