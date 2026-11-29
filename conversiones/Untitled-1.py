print("================================")
print("=== Conversión de Temperaturas ===")
print("================================")

# Solicitar la temperatura en Celsius
celsius = float(input("Digite la temperatura en grados Celsius: "))

# Convertir a Fahrenheit
fahrenheit = (celsius * 9 / 5) + 32

# Convertir a Kelvin
kelvin = celsius + 273.15

# Mostrar los resultados
print("\nResultados de la conversión:")
print("Temperatura en Celsius:", celsius, "°C")
print("Temperatura en Fahrenheit:", fahrenheit, "°F")
print("Temperatura en Kelvin:", kelvin, "K")

print("\nFin.")
print("=== División de dos números ===")

num1 = float(input("Digite el primer número: "))
num2 = float(input("Digite el segundo número: "))

if num2 != 0:
    resultado = num1 / num2
    print("El resultado de la división es:", resultado)

if num2 == 0:
    print("Error: no se puede dividir entre cero.")

print("Fin.")
print("=== Sistema de cálculo de promedio ===")

nombre = input("Digite el nombre del estudiante: ")

nota1 = float(input("Digite la nota de la materia 1: "))
nota2 = float(input("Digite la nota de la materia 2: "))
nota3 = float(input("Digite la nota de la materia 3: "))
nota4 = float(input("Digite la nota de la materia 4: "))
nota5 = float(input("Digite la nota de la materia 5: "))

promedio = (nota1 + nota2 + nota3 + nota4 + nota5) / 5

if promedio >= 3:
    print("Felicitaciones", nombre, "has aprobado.")
    print("Tu promedio es:", round(promedio, 2))

print("Fin.")

print("=== Uso de if y else ===")

x = 5

if x == 5:
    print("es 5")
else:
    print("no es 5")
    print("=== Comparación de números ===")

num1 = 5

if num1 == 5:
    print("El número es cinco")
else:
    print("El número no es cinco")

print("fin")