nombre = input("Digite su nombre: ")

print("Hola " + nombre)
print("Bienvenido al programa de operaciones matemáticas.")
nombre = input("Digite su nombre: ")

print("Hola " + nombre)
print("Bienvenido al programa de operaciones matemáticas.")

# 1. Suma
print("\n1. Suma")
a = float(input("Digite el primer número: "))
b = float(input("Digite el segundo número: "))

suma = a + b
print(nombre, "el resultado de la suma es:", suma)

# 2. Resta
print("\n2. Resta")
a = float(input("Digite el primer número: "))
b = float(input("Digite el segundo número: "))

resta = a - b
print(nombre, "el resultado de la resta es:", resta)

# 3. Multiplicación
print("\n3. Multiplicación")
a = float(input("Digite el primer número: "))
b = float(input("Digite el segundo número: "))

multiplicacion = a * b
print(nombre, "el resultado es:", multiplicacion)

# 4. Exponente
print("\n4. Exponente")
base = float(input("Digite la base: "))
exponente = float(input("Digite el exponente: "))

potencia = base ** exponente
print(nombre, "el resultado de la potencia es:", potencia)

# 5. Potencia al cuadrado
print("\n5. Potencia al cuadrado")
numero = float(input("Digite un número: "))

cuadrado = numero ** 2
print(nombre, "el resultado al cuadrado es:", cuadrado)

# 6. División
print("\n6. División")
a = float(input("Digite el dividendo: "))
b = float(input("Digite el divisor: "))

if b != 0:
    division = a / b
    print(nombre, "el resultado es:", division)
else:
    print(nombre, "error: no se puede dividir entre cero.")

# 7. Módulo
print("\n7. Módulo")
a = int(input("Digite el dividendo: "))
b = int(input("Digite el divisor: "))

if b != 0:
    modulo = a % b
    print(nombre, "el residuo es:", modulo)
else:
    print(nombre, "error: el divisor no puede ser cero.")

# 8. División entera
print("\n8. División entera")
a = int(input("Digite el dividendo: "))
b = int(input("Digite el divisor: "))

if b != 0:
    division_entera = a // b
    print(nombre, "el cociente entero es:", division_entera)
else:
    print(nombre, "error: no se puede dividir entre cero.")

print("\nGracias por utilizar el programa,", nombre)