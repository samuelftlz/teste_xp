from validador_numero import verificar_par_ou_impar

def test_numero_par():
    resultado = verificar_par_ou_impar(20)
    assert resultado == "par";

def test_numero_impar():
    resultado = verificar_par_ou_impar(5)
    assert resultado == "impar"