promedio = int(input("Ingrese su promedio de notas: "))
if (promedio < 0 or promedio > 20):
    print("Valor Inválido")
elif (promedio >= 0 and promedio <= 5):
    print("Deficiente")
elif (promedio >= 6 and promedio <= 10):
    print("Regular")
elif (promedio >= 11 and promedio <= 14):
    print("Bueno")
elif (promedio >= 15 and promedio <= 20):
    print("Excelente")