from contar_vogais import contar_vogais

def test_python():
    assert contar_vogais("python") == 1

def test_maiusculas():
    assert contar_vogais("AEIOU") == 5

def test_sem_vogais():
    assert contar_vogais("bcdfg") == 0

def test_frase_com_espaco():
    assert contar_vogais("Olá Mundo") == 3
    
def test_string_vazia():
    assert contar_vogais("") == 0

def test_numeros():
    assert contar_vogais("123") == 0