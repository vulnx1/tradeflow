def get_option_chain():
    # Mock data (simulate real option chain)
    return {
        "NIFTY": {
            "expiry": "2026-04-30",
            "data": [
                {
                    "strike": 23800,
                    "CE": {"ltp": 120, "oi": 15000},
                    "PE": {"ltp": 80, "oi": 12000}
                },
                {
                    "strike": 23900,
                    "CE": {"ltp": 95, "oi": 20000},
                    "PE": {"ltp": 110, "oi": 18000}
                },
                {
                    "strike": 24000,
                    "CE": {"ltp": 70, "oi": 22000},
                    "PE": {"ltp": 140, "oi": 25000}
                }
            ]
        }
    }
