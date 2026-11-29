print("=== Registro y validación de usuarios ===")

# Validar el nombre
nombre = input("Digite su nombre: ")

if nombre.replace(" ", "").isalpha():
    print("Nombre válido:", nombre.title())
else:
    print("Error: el nombre debe contener letras.")

# Validar la edad
edad = input("Digite su edad: ")

if edad.isnumeric():
    print("Edad válida:", edad)
else:
    print("Error: la edad debe contener números.")

# Validar el correo electrónico
correo = input("Digite su correo electrónico: ")
correo = correo.lower()

if correo.find("@") != -1 and correo.find(".") != -1:
    print("Correo válido:", correo)
else:
    print("Error: correo electrónico no válido.")

print("Fin.")