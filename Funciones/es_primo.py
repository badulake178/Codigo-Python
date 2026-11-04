
"""
Esta funcion determina si un número es primo o no. 
Un número primo es aquel que solo tiene dos divisores: 1 y él mismo. 
La función toma un número entero como entrada y devuelve True si el número es primo, y False en caso contrario.
"""
def is_primo(numero: int) -> bool:
    if numero == 1:
        return False

    for i in range(2, int(numero**0.5) + 1):
        if numero % i == 0:
            return False
        
    return True

for i in range(1, 20):
    if is_primo(i + 1):
        print(i + 1, end=" ")
print()