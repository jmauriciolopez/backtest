def detect_bos(df):
    last_high = df['high'].iloc[-2]
    prev_high = df['high'].iloc[-5:-2].max()

    last_low = df['low'].iloc[-2]
    prev_low = df['low'].iloc[-5:-2].min()

    if last_high > prev_high:
        return "BOS_ALCISTA"
    elif last_low < prev_low:
        return "BOS_BAJISTA"
    return None
