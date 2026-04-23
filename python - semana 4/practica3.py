peso = float(input("Ingrese el peso KG: "))
estatura = float(input("Ingrese la estatura en metros: "))

imc = peso / (estatura ** 2)
imc_red = round(imc, 2)

print(f"IMC: {imc_red}")

if imc < 18.5:
    print("Bajo Peso - Azul")
elif imc < 25:
    print("Normal - Verde")
elif imc < 30:
    print("Sobrepeso - Amarillo")
else: 
    print("Obesidad - Rojo")