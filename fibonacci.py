# Función recursiva para calcular Fibonacci
def fibonacci(n):
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n-1) + fibonacci(n-2)

# Imprimir la secuencia hasta n términos
n_terminos = 10  # puedes cambiarlo
print(f"Secuencia de Fibonacci con recursividad con {n_terminos} términos:")

for i in range(n_terminos):
    print(fibonacci(i), end=" ")




# Secuencia de Fibonacci sin recursividad
def fibonacci_iterativo(n):
    secuencia = []
    a, b = 0, 1
    for _ in range(n):
        secuencia.append(a)
        a, b = b, a + b
    return secuencia

# Ejemplo: mostrar los primeros 10 números
print("\n====================================================================")
n_terminos = 10
print(f"Secuencia de Fibonacci sin recursividad con {n_terminos} términos:")
print(fibonacci_iterativo(n_terminos))
