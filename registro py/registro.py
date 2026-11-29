print("===========================")
print("=== Registro de Usuarios ===")
print("===========================")

print("1. Registrar nombre")
print("2. Registrar edad")
print("3. Registrar correo electrónico")

opcion = input("Seleccione una opción: ")

if opcion == "1":
    nombre = input("Digite su nombre: ")
    print("Nombre registrado:", nombre)

elif opcion == "2":
    edad = input("Digite su edad: ")
    print("Edad registrada:", edad)

elif opcion == "3":
    correo = input("Digite su correo electrónico: ")
    print("Correo registrado:", correo)

else:
    print("Opción no válida.")

print("Fin.")