# Ronil Alfredo Gomez Palmera
# Grupo:213022_125
# Ingenieria Electronica
# Autoría Componente Practico

# Inicio y definición de variables
# Diccionario con las ventas iniciales
VENTAS_POR_MES = {
    "enero": 1500,
    "febrero": 2200,
    "marzo": 1800
}

# Límite para obtener bono
LIMITE_BONO = 5000


def solicitar_datos(mes):
    """
    Solicita el nombre del vendedor y las ventas del mes.
    """
    nombre_vendedor = input("Ingrese el nombre del vendedor: ")

    while True:
        try:
            ventas = float(input(f"Ingrese las ventas de {mes}: "))

            if ventas < 0:
                print("Las ventas no pueden ser negativas.")
            else:
                break

        except ValueError:
            print("Entrada inválida. Debe ingresar un número.")

    return nombre_vendedor, ventas


def agregar_ventas(diccionario, mes, monto):
    """
    Agrega las ventas del mes al diccionario.
    """
    diccionario[mes] = monto


def calcular_total(diccionario):
    """
    Calcula el total anual de ventas.
    """
    return sum(diccionario.values())


def revisar_bono(total_ventas, limite):
    """
    Verifica si el vendedor gana bono.
    """
    if total_ventas >= limite:
        bono = total_ventas * 0.10
        print(f"¡Felicidades! Usted ganó un bono de: ${bono:.2f}")
    else:
        faltante = limite - total_ventas
        print(f"No alcanza el bono. Le faltan ${faltante:.2f} en ventas.")


# Lista de meses restantes
meses_restantes = [
    "abril", "mayo", "junio",
    "julio", "agosto", "septiembre",
    "octubre", "noviembre", "diciembre"
]

# Registro de ventas
for mes in meses_restantes:

    print(f"\n--- Registro de ventas de {mes} ---")

    vendedor, nuevas_ventas = solicitar_datos(mes)

    agregar_ventas(VENTAS_POR_MES, mes, nuevas_ventas)

# Cálculo final
total_anual = calcular_total(VENTAS_POR_MES)

print("\n===== REPORTE FINAL =====")
print(f"Vendedor: {vendedor}")

print("\nVentas por mes:")
for mes, valor in VENTAS_POR_MES.items():
    print(f"{mes.capitalize()}: ${valor:.2f}")

print(f"\nTotal anual de ventas: ${total_anual:.2f}")

# Revisión del bono
revisar_bono(total_anual, LIMITE_BONO)
