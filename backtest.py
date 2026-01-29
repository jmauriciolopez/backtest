def backtest(df):
    trades = []

    for i in range(10, len(df)):
        window = df.iloc[:i]

        bos = detect_bos(window)
        if bos == "BOS_ALCISTA":
            entry = df.close.iloc[i]
            sl = df.low.iloc[i-1]
            tp = entry + (entry - sl) * 3

            trades.append({
                "entry": entry,
                "sl": sl,
                "tp": tp
            })

    return trades
