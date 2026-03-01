def calcular_imc(peso: float, altura: float) -> float:
    if peso <= 0:
        raise ValueError("Peso deve ser maior que zero.")
    if altura <= 0:
        raise ValueError("Altura deve ser maior que zero.")
    
    return round(peso / (altura ** 2), 2)