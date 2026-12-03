# ejercicio 1

# 2. Verificador de Edad y Acceso
# Pide al usuario su año de nacimiento. 
# Calcula su edad y muestra si es mayor de edad (18+). 
# Si tiene menos de 18, indica cuántos años le faltan 
# para la mayoría de edad.
AñoActual = 2026
añoNacimiento = int(input("Ingrese su año de nacimiento: "))
edad = AñoActual - añoNacimiento
añosFaltantes = 18 - edad
if edad >= 18:
    print(f"Usted tiene {edad} años. Es mayor de edad")
else:
    print(f"Tienes {edad} años. Usted es menor de edad, le faltan {añosFaltantes} años para ser mayor de edad.")

# ejercicio 2

