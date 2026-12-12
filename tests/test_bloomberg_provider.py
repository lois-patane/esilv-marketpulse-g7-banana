import pytest

from providers.bloomberg_provider import normalize_bloomberg_history

RAW_DATA = {
    "canonical_ticker": "AAPL",
    "observations": [
        {
            "observation_date": "2026-09-01",
            "open_value": 249.2,
            "high_value": 251.5,
            "low_value": 248,
            "close_value": 250,
            "volume_value": 38000000,
        }
    ],
}


def test_normalize_bloomberg_history_cas_nominal():
    resultat = normalize_bloomberg_history(RAW_DATA, "AAPL")
    assert resultat[0]["date"] == "2026-09-01"


def test_normalize_bloomberg_history_valeur_connue():
    resultat = normalize_bloomberg_history(RAW_DATA, "AAPL")
    assert resultat[0]["close"] == pytest.approx(250.0)


def test_normalize_bloomberg_history_cas_limite():
    raw_data = {"canonical_ticker": "AAPL", "observations": []}
    resultat = normalize_bloomberg_history(raw_data, "AAPL")
    assert resultat == []


def test_normalize_bloomberg_history_cas_erreur():
    with pytest.raises(ValueError):
        normalize_bloomberg_history(RAW_DATA, "SP500")
