# hola_mundo.py (Versión SIN respuestas)


# 1. Imprime "Hola, mundo"
#    Reemplaza el comentario con el código necesario para que, al ejecutar,
#    aparezca en pantalla la frase "Hola, mundo".
#    Ejemplo de uso: print("Mensaje")
# ---------------------------------------------------------------
# (tu código aquí)
print("Hola, mundo")



# 2. Imprime "Hola, Valeria" con el nombre en una variable
#    a) Concatenación usando comas
#    b) Concatenación usando +
# ---------------------------------------------------------------
nombre = "Valeria"


# a) Usando comas
# (tu código aquí)
print('Hola,', nombre)

# b) Usando +
# (tu código aquí)
print('Hola, ' + nombre)



# 3. Imprime "Hola 156!" con el número en una variable
#    a) Usando comas
#    b) Usando + (esto podría dar error si no conviertes el número a str)
# ---------------------------------------------------------------
numero = 156

# a) Usando comas
# (tu código aquí)
print("Hola", numero,"!")

# b) Usando +
# (tu código aquí)
# BONUS: Corrige el error con conversión de tipos si aparece.
print('Hola' + str(numero) + "!")



# 4. Imprime "Me encanta comer X e Y" con dos de tus comidas favoritas
#    a) Usando .format()
#    b) Usando f-strings
# ---------------------------------------------------------------
comida1 = "pizza"
comida2 = "hamburguesa"


# a) Con .format()
# (tu código aquí)
print("Me encanta comer {} e {}".format(comida1,comida2))

# b) Con f-string
# (tu código aquí)
print(f"Me encanta comer {comida1} e {comida2}")


comida3 = "sushi"
# Desafío bonus: Usa al menos un método de cadena adicional.
# Ejemplo: .upper(), .lower(), .replace(), etc.
# ---------------------------------------------------------------
# (tu código aquí)
print(f"Me encanta comer {comida1.upper()}, {comida2.lower()} y {comida3.upper()}")

# Desafío extra:
# Crear una lista con las letras separadas de la palabra
# "Parangaricutirimicuaro",
# Crear 4 variables con palabras utilizando las letras
# de esta lista. (Utilizando posiciones)
# Uniendolas en una frase final.

#Ejemplo: "Acuario"
listaletras = ["p","a","r","a","n","g","a","r","i","c","u","t","i","r","i","m","i","c","u","a","r","o"]
#Rio
palabra1 = listaletras[2].upper() + listaletras[8] + listaletras[21]
print(palabra1)
#Cortar
palabra2 = listaletras[9].upper() + listaletras[21] + listaletras[2] + listaletras[11] + listaletras[1] + listaletras[7]
print(palabra2)
#Pana
palabra3 = listaletras[0].upper() + listaletras[1] + listaletras[4] + listaletras[3]
print(palabra3)
#Aura
palabra4 =  listaletras[1].upper() + listaletras[10] + listaletras[2] + listaletras[1]
print(palabra4)


