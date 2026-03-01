import pytest
from validar_imc import calcular_imc

def test_imc_valido():
    assert calcular_imc(70, 1.75) == 22.86

def test_peso_zero():
    with pytest.raises(ValueError):
        calcular_imc(0, 1.75)

def test_altura_zero():
    with pytest.raises(ValueError):
        calcular_imc(70, 0)