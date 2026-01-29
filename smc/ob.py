def detect_order_block(df):
    last = df.iloc[-1]
    prev = df.iloc[-2]

    if last.close > last.open and prev.close < prev.open:
        return ("BULLISH_OB", prev.low, prev.high)

    if last.close < last.open and prev.close > prev.open:
        return ("BEARISH_OB", prev.low, prev.high)

    return None
