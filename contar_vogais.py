def contar_vogais(texto: str) -> int:
    vogais = "aeiouAEIOU"
    contador = 0
    
    for caractere in texto:
        if caractere in vogais:
            contador += 1
            
    return contador