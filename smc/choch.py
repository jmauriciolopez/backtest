def detect_choch(df, trend):
    if trend == "BAJISTA":
        if df.high.iloc[-2] > df.high.iloc[-5:-2].max():
            return "CHoCH_ALCISTA"
    elif trend == "ALCISTA":
        if df.low.iloc[-2] < df.low.iloc[-5:-2].min():
            return "CHoCH_BAJISTA"
    return None
