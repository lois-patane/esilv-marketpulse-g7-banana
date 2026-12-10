import pytest

from analytics import (
    align_series,
    calculate_average_close,
    calculate_base_100,
    calculate_period_return,
    calculate_relative_performance,
)


def test_align_series_keeps_only_common_dates():
    instrument = [
        {"date": "2026-01-01", "close": 100},
        {"date": "2026-01-02", "close": 110},
    ]
    benchmark = [
        {"date": "2026-01-02", "close": 200},
        {"date": "2026-01-03", "close": 210},
    ]

    aligned_instrument, aligned_benchmark = align_series(instrument, benchmark)

    assert len(aligned_instrument) == 1
    assert aligned_instrument[0]["date"] == "2026-01-02"
    assert aligned_benchmark[0]["date"] == "2026-01-02"


def test_calculate_period_return_known_value():
    prices = [{"close": 100}, {"close": 110}]

    assert calculate_period_return(prices) == pytest.approx(10.0)


def test_calculate_base_100_with_one_observation():
    prices = [{"date": "2026-01-01", "ticker": "AAPL", "close": 150}]
    result = calculate_base_100(prices)

    result = calculate_base_100(prices)

    assert result[0]["value"] == pytest.approx(100.0)


def test_calculate_relative_performance():
    assert calculate_relative_performance(10.0, 4.0) == pytest.approx(6.0)


def test_calculate_base_100_with_empty_input():
    with pytest.raises(IndexError):
        calculate_base_100([])


def test_calculate_average_close():
    prices = [{"close": 100}, {"close": 120}]
    assert calculate_average_close(prices) == pytest.approx(110.0)


def test_calculate_average_close_with_empty_input():
    with pytest.raises(ValueError):
        calculate_average_close([])
