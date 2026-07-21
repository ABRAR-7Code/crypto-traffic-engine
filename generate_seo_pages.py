import os
import random
import requests

# 🎯 MONETIZATION DIRECT LINKS (50/50 ROTATION)
AD_LINKS = [
    "https://omg10.com/4/11364473", # Monetag
    "https://www.effectivecpmnetwork.com/pv0zktnedc?key=1c57dc59bcf3b6f2e493aa5a06e299f3" # Adsterra
]

# 📝 PROGRAMMATIC SEO SPINTAX DATA
SEO_GREETINGS = ["Live Crypto Arbitrage Alert", "Real-Time Price Anomaly Detected", "Instant Liquidity Spread Matrix"]
SEO_INTROS = [
    "Exploit structural variance found across connected global orderbooks.",
    "Capitalize on public spot exchange gaps with secure real-time routing.",
    "Institutional depth validation for target pairs discovered on spot markets."
]

# TARGET COIN PAIRS FOR GENERATING PAGES
PAIRS = [
    {"base": "BTC", "quote": "USDT", "filename": "bitcoin-arbitrage-rate.html"},
    {"base": "ETH", "quote": "USDT", "filename": "ethereum-arbitrage-rate.html"},
    {"base": "SOL", "quote": "USDT", "filename": "solana-arbitrage-rate.html"},
    {"base": "XRP", "quote": "USDT", "filename": "ripple-arbitrage-rate.html"}
]

def fetch_market_prices(base, quote):
    """Binance aur KuCoin API se real-time prices fetch karne ki logic."""
    binance_url = f"https://api.binance.com/api/v3/ticker/price?symbol={base}{quote}"
    kucoin_url = f"https://api.kucoin.com/api/v1/market/orderbook/level1?symbol={base}-{quote}"
    
    p_binance, p_kucoin = None, None
    try:
        r = requests.get(binance_url, timeout=5)
        if r.status_code == 200: p_binance = float(r.json()['price'])
    except: pass

    try:
        r = requests.get(kucoin_url, timeout=5)
        if r.status_code == 200 and r.json()['data']: p_kucoin = float(r.json()['data']['price'])
    except: pass

    return p_binance, p_kucoin

def build_traffic_engine():
    # 1. Base html architecture load karein
    if not os.path.exists("template.html"):
        print("Error: template.html file nahi mili!")
        return
        
    with open("template.html", "r", encoding="utf-8") as f:
        template_content = f.read()

    print("🚀 Starting Traffic Engine File Generation...")

    # 2. Loop through pairs to create standalone static pages
    for pair in PAIRS:
        base, quote, filename = pair["base"], pair["quote"], pair["filename"]
        p_bin, p_ku = fetch_market_prices(base, quote)

        if not p_bin or not p_ku:
            print(f"⚠️ {base}/{quote} ka data nahi mil saka. Skipping...")
            continue

        # Calculate Spread direction
        if p_bin > p_ku:
            buy_from, sell_to = "KuCoin", "Binance"
            spread = p_bin - p_ku
            gap_pct = (spread / p_ku) * 100
            buy_price, sell_price = p_ku, p_bin
        else:
            buy_from, sell_to = "Binance", "KuCoin"
            spread = p_ku - p_bin
            gap_pct = (spread / p_bin) * 100
            buy_price, sell_price = p_bin, p_ku

        # Generate unique programmatic meta content for Google SEO
        title = f"{random.choice(SEO_GREETINGS)}: {base}/{quote} {gap_pct:.2f}% Spread Gaps"
        description = f"Compare live {base} buy/sell rates between Binance and KuCoin. {random.choice(SEO_INTROS)} Check execution routing stability."
        selected_ad = random.choice(AD_LINKS)

        # Replace template placeholders with real dynamic data
        page_content = template_content.replace("{TITLE}", title)\
                                       .replace("{DESCRIPTION}", description)\
                                       .replace("{BASE}", base)\
                                       .replace("{QUOTE}", quote)\
                                       .replace("{GAP}", f"{gap_pct:.2f}%")\
                                       .replace("{BUY_FROM}", buy_from)\
                                       .replace("{SELL_TO}", sell_to)\
                                       .replace("{BUY_PRICE}", f"${buy_price:,.4f}")\
                                       .replace("{SELL_PRICE}", f"${sell_price:,.4f}")\
                                       .replace("{AD_LINK}", selected_ad)

        # Save static HTML file
        with open(filename, "w", encoding="utf-8") as f:
            f.write(page_content)
        print(f"✅ Generated: {filename} with ad link rotation.")

if __name__ == "__main__":
    build_traffic_engine()