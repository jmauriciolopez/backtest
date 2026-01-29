from scanner import scan
from telegram import send_telegram

alerts = scan()

if not alerts:
    print("Sin señales")

for a in alerts:
    msg = f"""
📊 {a['symbol']}
BOS: {a['bos']}
CHoCH: {a['choch']}
"""
    send_telegram(msg)
