cat = input("Cateforia (A/B/C): ").upper()
horas = float(input("Horas: "))
años = int(input("Años de servicios: "))

if cat == "A" : tarifa = horas
elif cat == "B" : tarifa = horas
elif cat == "C" : tarifa = horas
else : print("Categoría inválida"); exit()

if años <= 3 : bono = 0.00
elif años >= 4 and años <= 10 : bono = 0.10
elif años >= 11 and años <= 17 : bono = 0.20
else: bono = 0
print(f"Sueldo: S/ S/. {tarifa * horas * (1 + bono):.2f}")