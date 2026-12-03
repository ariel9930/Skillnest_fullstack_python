#Condicionales

## IF - ELSE
# incluir la variable num en la impresion con interpolación.

# num = int(input("Ingrese un número: ")) #tipo INT - Numérico
# if num > 20:
#     print(f"Número {num} es mayor a 20")
# else:
#     print(f"Número {num} menor a 20")
# '''
# La variable num es menor a 20, por lo que el bloque de código de else será ejecutado.
# Es decir que vamos a imprimir "Número menor a 20"
# '''
# conidcion if - elif - else
# calificaciones:
# Ingresar una calificacion y comprobar si es:
# sobre saliente  > 6
# aprobado > 4
# reprobado < 4
nota = float(input("Ingrese su nota: "))
if nota <= 7 and nota >= 6:
    print("Sobresaliente!")
elif nota < 6.0 and nota >= 4.0:
    print("Aprovado")
elif nota >= 4 and nota >= 1:
    print("Reprobado")
else:
    print("Porfavor ingresar dato valido para el sistema")
'''
A pesar de que num es mayor que 50 y 100, la primera condicional que se cumpla es la única que se ejecutará.
Es por eso que solo imprimirá: "Número mayor a 50"
# '''
# if num < 60:
#     print("Número menor a 50")

#No se cumple con la condicional, por lo que no se ejecuta el bloque de código