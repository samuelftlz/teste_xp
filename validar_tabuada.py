def gerar_tabuada(numero: int) -> list:
    if numero < 1 or numero > 10:
        raise ValueError("Número deve estar entre 1 e 10.")
    
    return [numero * i for i in range(1, 11)]