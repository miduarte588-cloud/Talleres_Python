print("=================")
print("=== Conversor ===")
print("=================")

print("\nMenú de opciones:")

print("1. Convertir de número a palabra.")
print("2. Convertir de palabra a número.")

opcion = input("¿Cuál es la opción deseada?: ")

if opcion == "1":
    print("\nConversor de número a palabra")

    numero = int(input("Digite un número del 1 al 5: "))

    if numero == 1:
        print("El número es UNO")
    elif numero == 2:
        print("El número es DOS")
    elif numero == 3:
        print("El número es TRES")
    elif numero == 4:
        print("El número es CUATRO")
    elif numero == 5:
        print("El número es CINCO")
    else:
        print("El número seleccionado no está registrado.")

elif opcion == "2":
    print("\nConversor de palabra a número")

    palabra = input("Digite una palabra: ")
    palabra = palabra.lower()

    if palabra == "uno":
        print("El número es 1")
    elif palabra == "dos":
        print("El número es 2")
    elif palabra == "tres":
        print("El número es 3")
    elif palabra == "cuatro":
        print("El número es 4")
    elif palabra == "cinco":
        print("El número es 5")
    else:
        print("La palabra no está registrada.")

else:
    print("Opción no válida.")

print("Fin.")