"""Technische Indikatoren – reines Python, keine schweren Abhängigkeiten."""

from __future__ import annotations

from typing import List, Optional, Tuple


def sma(values: List[float], period: int) -> Optional[float]:
    if len(values) < period:
        return None
    return sum(values[-period:]) / period


def ema_series(values: List[float], period: int) -> List[Optional[float]]:
    if len(values) < period:
        return [None] * len(values)
    k = 2 / (period + 1)
    result: List[Optional[float]] = [None] * (period - 1)
    seed = sum(values[:period]) / period
    result.append(seed)
    for i in range(period, len(values)):
        prev = result[-1]
        result.append(values[i] * k + prev * (1 - k))
    return result


def rsi(closes: List[float], period: int = 14) -> Optional[float]:
    if len(closes) < period + 1:
        return None
    gains, losses = [], []
    for i in range(1, len(closes)):
        diff = closes[i] - closes[i - 1]
        gains.append(max(diff, 0))
        losses.append(max(-diff, 0))
    avg_gain = sum(gains[-period:]) / period
    avg_loss = sum(losses[-period:]) / period
    if avg_loss == 0:
        return 100.0
    rs = avg_gain / avg_loss
    return 100 - (100 / (1 + rs))


def support_resistance(
    highs: List[float], lows: List[float], lookback: int = 20
) -> Tuple[Optional[float], Optional[float]]:
    if len(highs) < lookback or len(lows) < lookback:
        return None, None
    return min(lows[-lookback:]), max(highs[-lookback:])


def pct_change(current: float, previous: float) -> float:
    if previous == 0:
        return 0.0
    return ((current - previous) / previous) * 100
