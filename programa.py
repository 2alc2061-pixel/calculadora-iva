ingreso = float(input("Ingresos: "))
gastos = float(input("Gastos: "))

iva = ingreso * 0.21
resultado = ingreso - gastos - iva

print("IVA:", iva)
print("Resultado final:", resultado)

input("Presioná Enter para cerrar...")