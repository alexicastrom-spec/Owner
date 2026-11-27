def calcular_total(n1,n2,n3):
    suma = n1+n2+n3
    suma_EX = f"Total de gastos: ${float(suma)}"
    return suma_EX

def calcular_promedio(n1,n2,n3):
    promedio = (n1+n2+n3)/3
    promedio_EX = f"Promedio de gastos: ${float(promedio)}"
    return promedio_EX

def clasificar_gasto(n1,n2,n3):
    monto_total = n1+n2+n3
    if monto_total > 0 and monto_total <= 5000:
        clasificacion = "Gasto bajo"
    elif monto_total > 5000 and monto_total <= 10000:
        clasificacion = "Gasto moderado"
    elif monto_total > 10000:
        clasificacion = "Gasto elevado"
    clasificacion_EX = f"Clasificacion: {clasificacion}"
    return clasificacion_EX

print("================================")
print("     CALCULADORA DE GASTOS")
print("================================")
print("")

def main():
    while(True):
        try:
            n1 = int(input("Ingrese el primer gasto: "))
            n2 = int(input("Ingrese el segundo gasto: "))
            n3 = int(input("Ingrese el tercer gasto: "))
        except:
            print("")
            print("ERROR: INGRESE UN VALOR NUMERICO")
            print("")
            continue
        print("")

        print("================================")
        print("         RESULTADOS")
        print("================================")
        print("")

        print (calcular_total(n1,n2,n3))
        print (calcular_promedio(n1,n2,n3))
        print (clasificar_gasto(n1,n2,n3))
        break

print (main())