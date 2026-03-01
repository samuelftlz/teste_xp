import pytest
from validar_tabuada import gerar_tabuada

def test_numero_2():
    assert gerar_tabuada(2) == [2, 4, 6, 8, 10, 12, 14, 16, 18, 20]

def test_numero_5():
    assert gerar_tabuada(5) == [5, 10, 15, 20, 25, 30, 35, 40, 45, 50]

def test_numero_zero():
    with pytest.raises(ValueError):
        gerar_tabuada(0)

def test_numero_11():
    with pytest.raises(ValueError):
        gerar_tabuada(11)

def test_numero_negativo():
    with pytest.raises(ValueError):
        gerar_tabuada(-3)