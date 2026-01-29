def detect_fvg(df):
    fvg_zones = []
    for i in range(2, len(df)):
        if df.low.iloc[i] > df.high.iloc[i-2]:
            fvg_zones.append({
                "type": "BULLISH",
                "from": df.high.iloc[i-2],
                "to": df.low.iloc[i]
            })
        elif df.high.iloc[i] < df.low.iloc[i-2]:
            fvg_zones.append({
                "type": "BEARISH",
                "from": df.high.iloc[i],
                "to": df.low.iloc[i-2]
            })
    return fvg_zones
