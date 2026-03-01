from validar_maior_numero import maior_numero

def test_tres_numeros_diferentes():
    assert maior_numero(5, 2, 8) == 8

def test_empate_dois_numeros():
    assert maior_numero(10, 10, 5) == 10

def test_numeros_negativos():
    assert maior_numero(-1, -5, -3) == -1

def test_todos_iguais():
    assert maior_numero(7, 7, 7) == 7

def test_numeros_decimais():
    assert maior_numero(2.5, 3.1, 1.9) == 3.1