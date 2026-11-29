print("=== Cálculo de áreas ===")

print("1. Círculo")
print("2. Cuadrado")
print("3. Rectángulo")

opcion = input("Seleccione una figura: ")

if opcion == "1":
    radio = float(input("Digite el radio: "))
    area = 3.1416 * radio ** 2
    print("El área del círculo es:", area)

elif opcion == "2":
    lado = float(input("Digite la longitud del lado: "))
    area = lado ** 2
    print("El área del cuadrado es:", area)

elif opcion == "3":
    largo = float(input("Digite el largo: "))
    ancho = float(input("Digite el ancho: "))
    area = largo * ancho
    print("El área del rectángulo es:", area)

else:
    print("Error: opción no válida.")

print("Fin")