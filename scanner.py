from tvDatafeed import TvDatafeed, Interval

tv = TvDatafeed()

SYMBOLS = ["BTCUSDT", "ETHUSDT", "XRPUSDT"]
EXCHANGE = "BINANCE"

def scan():
    alerts = []

    for symbol in SYMBOLS:
        df_h1 = tv.get_hist(symbol, EXCHANGE, Interval.in_1_hour, 200)
        df_m5 = tv.get_hist(symbol, EXCHANGE, Interval.in_5_minute, 300)

        bos = detect_bos(df_m5)
        choch = detect_choch(df_m5, trend="BAJISTA")
        fvg = detect_fvg(df_m5)

        if bos or choch:
            alerts.append({
                "symbol": symbol,
                "bos": bos,
                "choch": choch,
                "fvg": bool(fvg)
            })

    return alerts
