"""Lê o estado de cada timeframe e detecta os eventos/setups do método."""
import math

import numpy as np
import pandas as pd

from . import levels as lv


def _f(x, nd=2):
    if x is None or (isinstance(x, float) and math.isnan(x)):
        return None
    return round(float(x), nd)


def _side(a, b):
    if a is None or b is None or np.isnan(a) or np.isnan(b):
        return 0
    return 1 if a > b else -1


def cross_event(x: pd.Series, y) -> dict:
    """Evento da última vela fechada de x contra y (série ou número), no vocabulário do método."""
    yy = y if isinstance(y, pd.Series) else pd.Series(y, index=x.index)
    if len(x) < 3:
        return {"pos": None, "event": None}
    s = [_side(x.iloc[i], yy.iloc[i]) for i in (-3, -2, -1)]
    pos = "ACIMA" if s[2] > 0 else "ABAIXO" if s[2] < 0 else None
    if 0 in s:
        return {"pos": pos, "event": None}
    if s[2] != s[1] and s[1] != s[0]:
        ev = "ANULOU (voltou " + pos + ")"
    elif s[2] != s[1]:
        ev = "ROMPEU PRA CIMA (confirma/anula na proxima vela)" if s[2] > 0 else "PERDEU (confirma/anula na proxima vela)"
    elif s[1] != s[0]:
        ev = "CONFIRMOU " + pos
    else:
        ev = None
    return {"pos": pos, "event": ev}


def bars_since(mask: pd.Series):
    idx = np.flatnonzero(mask.to_numpy())
    return None if len(idx) == 0 else int(len(mask) - 1 - idx[-1])


def long_divergence(df: pd.DataFrame, lookback: int = 150, recent: int = 10,
                    rsi_low: float = 35.0, rsi_high: float = 65.0) -> dict | None:
    """Divergência entre o extremo recente (últimas `recent` velas) e o extremo de RSI
    mais forte do trecho anterior (até `lookback` velas atrás).

    Alta: RSI de referência < rsi_low, RSI recente ainda < rsi_low, mínima recente do
    preço ABAIXO da mínima da referência e fundo recente do RSI ACIMA do da referência.
    Como a referência é o RSI mais baixo do trecho anterior, nenhum fundo de RSI no meio
    a "desfez". Baixa: espelho com máximas e RSI > rsi_high.
    """
    if len(df) < lookback or not {"low", "high", "rsi"} <= set(df.columns):
        return None
    win = df.iloc[-lookback:]
    old, new = win.iloc[:-recent], win.iloc[-recent:]
    r_old, r_new = old["rsi"].dropna(), new["rsi"].dropna()
    if r_old.empty or r_new.empty:
        return None

    def _when(ix):
        if "time" in df.columns:
            return str(df.loc[ix, "time"])
        return str(ix)

    def _ref_price(ix, col, fn):
        pos = df.index.get_loc(ix)
        return float(getattr(df[col].iloc[max(0, pos - 2): pos + 3], fn)())

    # alta
    ix = r_old.idxmin()
    ref_rsi, now_rsi = float(r_old.loc[ix]), float(r_new.min())
    ref_px, now_px = _ref_price(ix, "low", "min"), float(new["low"].min())
    if ref_rsi < rsi_low and now_rsi < rsi_low and now_px < ref_px and now_rsi > ref_rsi:
        return {"tipo": "bullish",
                "referencia": {"quando": _when(ix), "preco": _f(ref_px), "rsi": _f(ref_rsi)},
                "atual": {"preco": _f(now_px), "rsi": _f(now_rsi)},
                "velas_entre": int(len(df) - 1 - df.index.get_loc(ix))}
    # baixa
    ix = r_old.idxmax()
    ref_rsi, now_rsi = float(r_old.loc[ix]), float(r_new.max())
    ref_px, now_px = _ref_price(ix, "high", "max"), float(new["high"].max())
    if ref_rsi > rsi_high and now_rsi > rsi_high and now_px > ref_px and now_rsi < ref_rsi:
        return {"tipo": "bearish",
                "referencia": {"quando": _when(ix), "preco": _f(ref_px), "rsi": _f(ref_rsi)},
                "atual": {"preco": _f(now_px), "rsi": _f(now_rsi)},
                "velas_entre": int(len(df) - 1 - df.index.get_loc(ix))}
    return None


def tf_state(tf: str, df: pd.DataFrame, cfg: dict) -> dict:
    last = df.iloc[-1]
    prev = df.iloc[-2]
    close = float(last["close"])
    st = {
        "tf": tf,
        "bar_open": df.index[-1].isoformat(),
        "bar_close": pd.Timestamp(last["end"]).isoformat(),
        "open": _f(last["open"]), "high": _f(last["high"]), "low": _f(last["low"]), "close": _f(close),
        "change_pct": _f((close / prev["close"] - 1) * 100),
        "bars_available": int(len(df)),
    }

    # Médias
    mas = {}
    for col in [c for c in df.columns if c.startswith(("ma", "ema"))]:
        val = last[col]
        if pd.isna(val):
            continue
        ev = cross_event(df["close"], df[col])
        tol = val * 0.0015  # "toque perfeito": pavio a até 0,15% da média conta como toque
        touched = bool(last["low"] - tol <= val <= last["high"] + tol)
        mas[col] = {"value": _f(val), "dist_pct": _f((close / val - 1) * 100), "touched_wick": touched, **ev}
    st["mas"] = mas
    below = {k: v for k, v in mas.items() if v["value"] < close}
    above = {k: v for k, v in mas.items() if v["value"] > close}
    st["support_mas"] = sorted(below, key=lambda k: -below[k]["value"])[:3]
    st["resistance_mas"] = sorted(above, key=lambda k: above[k]["value"])[:3]
    # Escada completa (para alvos e stops no estilo do Dollynho: alvo = média mais à frente, stop = média logo atrás)
    st["ladder_below"] = [[k, below[k]["value"]] for k in sorted(below, key=lambda k: -below[k]["value"])]
    st["ladder_above"] = [[k, above[k]["value"]] for k in sorted(above, key=lambda k: above[k]["value"])]
    st["wick_touches"] = [k for k, v in mas.items() if v["touched_wick"]]

    # Cruzamentos da MA7 com as médias que o Dollynho/Raicher citam ("MA7 cruzando bearish a MA343", "7x21", "7x343")
    crosses = []
    if "ma7" in df:
        m7 = df["ma7"]
        for n in (21, 49, 77, 200, 231, 343, 539, 686, 1372, 1617):
            col = f"ma{n}"
            if col not in df or pd.isna(df[col].iloc[-1]):
                continue
            ev = cross_event(m7, df[col])
            gap = (m7 - df[col]) / df[col] * 100
            g_now, g_prev = float(gap.iloc[-1]), float(gap.iloc[-4]) if len(gap) > 4 else float("nan")
            converging = (not math.isnan(g_prev)) and abs(g_now) < abs(g_prev)
            near = abs(g_now) <= 1.0 and converging
            if ev["event"] or near:
                if ev["event"]:
                    direction = "bullish" if ev["pos"] == "ACIMA" else "bearish"
                else:  # ainda não cruzou: MA7 acima e se aproximando = cruzando para baixo
                    direction = "bearish" if g_now > 0 else "bullish"
                crosses.append({"par": f"MA7 x MA{n}", "event": ev["event"], "ma7_pos": ev["pos"],
                                "gap_pct": _f(g_now), "cruzando": near and not ev["event"],
                                "direcao": direction})
    st["ma_crosses"] = crosses

    # Cruzes do indicador Raicher Strategy 2 (calibracao/raicher_strategy2.md): cor = par de médias, qualquer sentido.
    cruzes = []
    for cor, a, b in (("amarela", 21, 77), ("branca", 77, 231), ("vermelha", 686, 1372),
                      ("laranja", 686, 2744), ("verde", 1372, 2744)):
        ca, cb = f"ma{a}", f"ma{b}"
        if ca not in df or cb not in df:
            continue
        diff = (df[ca] - df[cb]).dropna()
        if len(diff) < 2:
            continue
        mudou = diff[(diff.shift() * diff) < 0]
        ultima = None
        if len(mudou):
            t = mudou.index[-1]
            ultima = {"quando": str(t), "sentido": "bullish" if mudou.iloc[-1] > 0 else "bearish",
                      "valor": _f(df[ca].loc[t]), "velas_atras": int(len(diff) - 1 - diff.index.get_loc(t))}
        cruzes.append({"cruz": cor, "par": f"MA{a} x MA{b}",
                       "nova_no_fechamento": bool(ultima and ultima["velas_atras"] == 0),
                       "ultima": ultima})
    st["cruzes_rs2"] = cruzes

    # Projeções das médias (modo "flat" do Raicher Strategy: preço parado no último fechamento).
    closes = df["close"].dropna().to_numpy()
    ult = float(closes[-1]) if len(closes) else None

    def ma_proj(n, k, p):
        # SMA n daqui a k velas, supondo as k velas novas fechando em p
        if len(closes) < n:
            return None
        if k >= n:
            return p
        return (closes[len(closes) - (n - k):].sum() + k * p) / n

    proj = {"base": "preço parado no último fechamento", "ma7_proxima_vela": _f(ma_proj(7, 1, ult)) if ult else None,
            "cruzamentos": []}
    for a, b in ((7, 21), (7, 77), (7, 343), (21, 77), (77, 231)):
        if ult is None or len(closes) < b:
            continue
        agora = closes[-a:].mean() - closes[-b:].mean()
        velas = None
        for k in range(1, 11):
            d = ma_proj(a, k, ult) - ma_proj(b, k, ult)
            if d * agora < 0:
                velas = k
                break
        sa, sb = closes[-(a - 1):].sum(), closes[-(b - 1):].sum()
        preco = (sb / b - sa / a) / (1 / a - 1 / b)  # fechamento que faz o cruzamento já na próxima vela
        proj["cruzamentos"].append({
            "par": f"MA{a} x MA{b}", "MA_curta_esta": "ACIMA" if agora > 0 else "ABAIXO",
            "velas_para_cruzar_preco_parado": velas,
            "preco_para_cruzar_na_proxima": _f(preco) if preco > 0 else None,
            "distancia_pct": _f((preco / ult - 1) * 100) if preco > 0 else None})
    st["projecoes"] = proj

    # RSI
    r = df["rsi"]
    rnow = float(r.iloc[-1])
    auto = lv.auto_levels(r)
    known = {**cfg.get("rsi_template", {}), **cfg["known_rsi_levels"].get(tf, {})}
    labeled = lv.label(auto, rnow)
    lowest_inf = min((x["value"] for x in auto if x["value"] < 50), default=30.0)
    st["rsi"] = {
        "value": _f(rnow), "ma": _f(df["rsi_ma"].iloc[-1]),
        "vs_ma": cross_event(r, df["rsi_ma"]),
        "vs_50": cross_event(r, 50.0),
        "levels_auto": labeled,
        "levels_known": known,
        "level_events": {f"{x['value']}": cross_event(r, x["value"]) for x in auto},
        "nearest_above": min((x for x in labeled if x["value"] > rnow), key=lambda x: x["value"], default=None),
        "nearest_below": max((x for x in labeled if x["value"] < rnow), key=lambda x: x["value"], default=None),
        "reset_level": lowest_inf,
        "bars_since_reset": bars_since(r <= lowest_inf),
        "calibration": lv.calibration(auto, cfg["known_rsi_levels"].get(tf, {})),
        "known_level_events": {name: cross_event(r, val) for name, val in known.items()},
        "known_nearest_above": min(((n, v) for n, v in known.items() if v > rnow), key=lambda x: x[1], default=None),
        "known_nearest_below": max(((n, v) for n, v in known.items() if v < rnow), key=lambda x: x[1], default=None),
        "in_traps_zone": bool(cfg["traps_zone"][0] <= rnow <= cfg["traps_zone"][1]) if "traps_zone" in cfg else None,
    }
    # Divergência simples: preço fez low menor e RSI low maior nas últimas 30 velas (ou o contrário)
    win = df.iloc[-30:]
    if len(win) >= 30:
        a, b = win.iloc[:15], win.iloc[15:]
        bull = b["low"].min() < a["low"].min() and b["rsi"].min() > a["rsi"].min()
        bear = b["high"].max() > a["high"].max() and b["rsi"].max() < a["rsi"].max()
        st["rsi"]["divergence"] = "bullish" if bull else "bearish" if bear else None
    # Divergência de longo alcance (05/12/2026): compara o fundo/topo atual do RSI com o
    # fundo/topo de RSI mais extremo das últimas ~150 velas (Dollynho 05/12 21:00 no 686:
    # fundo de RSI de 14/11 x fundo atual, que a janela de 30 velas não enxergava).
    st["rsi"]["divergencia_longa"] = long_divergence(df)

    # StochRSI
    k, d = df["stoch_k"], df["stoch_d"]
    kn, dn = float(k.iloc[-1]), float(d.iloc[-1])
    kc = cross_event(k, d)
    st["stoch"] = {
        "k": _f(kn), "d": _f(dn),
        "cross": ("bullish" if kc["pos"] == "ACIMA" else "bearish") if kc["event"] and kc["event"].startswith(("ROMPEU", "PERDEU")) else None,
        "k_vs_d": kc,
        "zone": "ZERADO" if kn <= 5 else "abaixo de 20" if kn < 20 else "TETO" if kn >= 95 else "acima de 80" if kn > 80 else "range 20-80",
        "levels": {name: cross_event(k, val) for name, val in cfg.get("stoch_levels", {"20": 20.0, "80": 80.0}).items()},
    }
    st["horizontal_levels"] = {n: {"value": v, "dist_pct": _f((close / v - 1) * 100), **cross_event(df["close"], float(v))}
                               for n, v in cfg.get("horizontal_levels", {}).items()}
    if "pi_111" in df and not pd.isna(last.get("pi_111", np.nan)):
        st["picycle_ratio_pct"] = _f(last["pi_111"] / last["pi_350x2"] * 100)
    return st


def setups(tfs: dict, states: dict, cfg: dict) -> list:
    out = []
    a = cfg["alerts"]

    # BBB no 2D
    if "2D" in tfs:
        d2 = tfs["2D"].iloc[-1]
        b = cfg["bbb"]
        ma = d2.get(f"ma{b['ma']}")
        c1 = bool(d2["close"] < ma) if not pd.isna(ma) else False
        c2 = bool(d2["rsi"] < b["rsi"])
        c3 = bool(d2["stoch_k"] < b["stoch_k"])
        out.append({"tf": "2D", "setup": "BBB (2D)", "active": c1 and c2 and c3,
                    "near": bool(c1 and d2["rsi"] < b["rsi"] + 5 and d2["stoch_k"] < 30),
                    "detail": {"abaixo_ma200": c1, "rsi": _f(d2["rsi"]), "rsi_lt_25_78": c2,
                               "rsi_lt_26_21": bool(d2["rsi"] < b.get("rsi_raicher", 26.21)),
                               "stoch_k": _f(d2["stoch_k"]), "stoch_lt_20_44": c3}})
        x77 = cross_event(tfs["2D"]["ma77"], tfs["2D"]["ma200"])
        out.append({"tf": "2D", "setup": "2D MA77 x MA200", "active": bool(x77["event"]), "near": False,
                    "detail": {"ma77_vs_ma200": x77["pos"], "event": x77["event"]}})

    # Agulhada
    for tf, trio in cfg["agulhada"].items():
        if tf not in tfs:
            continue
        df = tfs[tf]
        f, m, s = (df[f"ma{n}"] for n in trio)
        ok = (f > m) & (m > s)
        recent = bool(ok.iloc[-1] and not ok.iloc[-4:-1].all())
        trio_now = [float(x.iloc[-1]) for x in (f, m, s)]
        spread = (max(trio_now) - min(trio_now)) / float(df["close"].iloc[-1]) * 100
        det = {"medias": trio, "ordem_7_21_longa": bool(ok.iloc[-1]), "squeeze_pct": _f(spread)}
        starts = np.flatnonzero((ok & ~ok.shift(1, fill_value=False)).to_numpy())
        if len(starts):
            i0 = starts[-1]
            det["ultima_agulhada"] = df.index[i0].date().isoformat()
            c0 = float(df["close"].iloc[i0])
            det["drawdown_desde_pct"] = _f((float(df["low"].iloc[i0:].min()) / c0 - 1) * 100)
        out.append({"tf": tf, "setup": f"Agulhada {tf} ({'/'.join(map(str, trio))})", "active": recent,
                    "near": (not ok.iloc[-1]) and spread < a["agulhada_squeeze_pct"], "detail": det})

    # BTFD (MonkeyStrategy)
    for tf, n in cfg["btfd"].items():
        m = states.get(tf, {}).get("mas", {}).get(f"ma{n}")
        if not m:
            continue
        near = abs(m["dist_pct"]) <= a["ma343_touch_pct"] * 2
        out.append({"tf": tf, "setup": f"BTFD MA{n} {tf}", "active": m["touched_wick"] or near, "near": abs(m["dist_pct"]) <= 4,
                    "detail": m})

    # Matrix do 343
    for tf in a["timeframes_ma343"]:
        m = states.get(tf, {}).get("mas", {}).get("ma343")
        if not m:
            continue
        hit = m["touched_wick"] or abs(m["dist_pct"]) <= a["ma343_touch_pct"]
        out.append({"tf": tf, "setup": f"MA343 {tf}", "active": hit, "near": abs(m["dist_pct"]) <= 3 * a["ma343_touch_pct"],
                    "detail": m})

    # Ciclo do Semanal: resets do RSI abaixo de 30
    if "1W" in tfs:
        r = tfs["1W"]["rsi"]
        below = r < 30
        entries = int((below & ~below.shift(1, fill_value=False)).sum())
        out.append({"tf": "1W", "setup": "Reset RSI < 30 (1W)", "active": bool(below.iloc[-1] and not below.iloc[-2]),
                    "near": float(r.iloc[-1]) < 35, "detail": {"rsi": _f(r.iloc[-1]), "resets_na_historia": entries}})
    return out
