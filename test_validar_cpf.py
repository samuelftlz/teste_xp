from validar_cpf import validar_cpf

def test_cpf_valido():
    assert validar_cpf("12345678909") is True

def test_cpf_com_10_digitos():
    assert validar_cpf("1234567890") is False

def test_cpf_com_caracteres_especiais():
    assert validar_cpf("123.456.789-09") is False

def test_cpf_com_letras():
    assert validar_cpf("abcdefghijk") is False

def test_cpf_11_digitos_repetidos():
    assert validar_cpf("11111111111") is True

def test_cpf_vazio():
    assert validar_cpf("") is False