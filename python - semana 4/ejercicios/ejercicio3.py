parcial = float(input("Ingrese examen parcial: "))
final = float(input("Ingrese examen final: "))
p1 = float(input("Ingrese práctica 1: "))
p2 = float(input("Ingrese práctica 2: "))
p3 = float(input("Ingrese práctica 3: "))

menor = min(p1, min(p2, p3))
prom_par = (p1 + p2 + p3 - menor) / 2
prom_fin = (parcial + final + prom_par) / 2

if prom_fin >= 18:
    print("Excelente")
elif prom_fin >= 14:
    print("Bueno")
elif prom_fin >= 10:
    print("Regular")
else:
    print("Deficiente")