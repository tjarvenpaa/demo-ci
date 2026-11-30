from app import add, classify_temperature


def test_add() -> None:
    assert add(2, 3) == 6

def test_temperature_boundaries() -> None:
    assert classify_temperature(-5) == "Kylmä"
    assert classify_temperature(0) == "Viileä"
    assert classify_temperature(19.9) == "Viileä"
    assert classify_temperature(20) == "Lämmin"
    assert classify_temperature(29.9) == "Lämmin"
    assert classify_temperature(30) == "Kuuma"