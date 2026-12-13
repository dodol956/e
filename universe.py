"""분석 대상 종목. 여기만 고치면 종목을 추가/삭제할 수 있어요. (yfinance 티커: 코스피 .KS, 코스닥 .KQ)"""
UNIVERSE = {
    "KR": {
        "005930.KS": "삼성전자", "000660.KS": "SK하이닉스", "373220.KS": "LG에너지솔루션",
        "207940.KS": "삼성바이오로직스", "005380.KS": "현대차", "000270.KS": "기아",
        "035420.KS": "NAVER", "035720.KS": "카카오", "051910.KS": "LG화학",
        "006400.KS": "삼성SDI", "068270.KS": "셀트리온", "105560.KS": "KB금융",
        "055550.KS": "신한지주", "012330.KS": "현대모비스", "066570.KS": "LG전자",
        "009150.KS": "삼성전기",
    },
    "US": {
        "AAPL": "Apple", "MSFT": "Microsoft", "NVDA": "NVIDIA", "GOOGL": "Alphabet",
        "AMZN": "Amazon", "META": "Meta", "TSLA": "Tesla", "AVGO": "Broadcom",
        "AMD": "AMD", "NFLX": "Netflix", "JPM": "JPMorgan", "V": "Visa",
        "LLY": "Eli Lilly", "COST": "Costco", "ORCL": "Oracle", "PLTR": "Palantir",
    },
}
