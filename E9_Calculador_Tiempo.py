print ("------- CONVERSION DE hrs - min - seg -------")

print()

seg = int(input("Ingresa la cantidad de segundos a convertir: "))

hrs = seg/3600
min = seg/60
sec = seg%60

print() 

print ("------- CONVERSIONES -------")

print()

print(f"HORAS: {hrs}")
print(f"MINUTOS: {min}")
print(f"SEGUNDOS RESTANTES: {sec}")
