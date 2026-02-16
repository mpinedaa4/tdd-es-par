def es_par(n: int) -> bool:
    """
    Devuelve True si 'n' es un número par; en caso contrario, False.
    """
    return n % 2 == 0

def es_multiplo_de(n: int, m: int) -> bool:
    """
    Decuelve True si 'n' es múltiplo de 'm'. Devuelve False en caso contrario
    """
    if m == 0: # Evita división por 0
        return False
    return n % m == 0