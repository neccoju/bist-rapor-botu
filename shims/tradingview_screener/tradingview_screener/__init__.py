"""Yer tutucu tradingview_screener.

Gercek paket PyPI'dan kaldirildi; borsapy 0.10.x import aninda bunu istiyor.
KAP toplama/yorumlama yalniz borsapy.Ticker ve companies() kullanir, scanner'i
kullanmaz. Scanner cagrilirsa acik bir hata verir.
"""


class _Unavailable:
    def __init__(self, *args, **kwargs):
        raise RuntimeError("tradingview-screener kurulu degil (yer tutucu); borsapy scanner kullanilamaz.")


class Query(_Unavailable):
    pass


def col(*args, **kwargs):
    raise RuntimeError("tradingview-screener kurulu degil (yer tutucu); borsapy scanner kullanilamaz.")
