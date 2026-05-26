# Ronil Alfredo Gomez Palmera
# Grupo:213022_125
# Ingenieria Electronica 
# Autoría propia

# Definicon de las dimensiones
empleados = 4
dias = 3

# Inicio de las matrices
A = []
B = []
C = []

print("Ingreso de datos para la matriz A (tareas completadas):")
for i in range(empleados):
    fila = []
    for j in range(dias):
        valor = int(input(f"Empleado {i+1}, Día {j+1}: "))
        fila.append(valor)
    A.append(fila)

print("\nIngreso de datos para la matriz B (tiempo por tarea en minutos):")
for i in range(empleados):
    fila = []
    for j in range(dias):
        valor = int(input(f"Empleado {i+1}, Día {j+1}: "))
        fila.append(valor)
    B.append(fila)

# Cálculo de matriz C
for i in range(empleados):
    fila = []
    for j in range(dias):
        fila.append(A[i][j] * B[i][j])
    C.append(fila)

# Mostrar matriz C
print("\nMatriz C (tiempo total trabajado):")
for fila in C:
    print(fila)

# Cálculo total por empleado
totales_empleados = []
for i in range(empleados):
    total = sum(C[i])
    totales_empleados.append(total)

# Empleado con mayor tiempo
max_empleado = max(totales_empleados)
indice_empleado = totales_empleados.index(max_empleado)

# Cálculo total por día
totales_dias = []
for j in range(dias):
    total = 0
    for i in range(empleados):
        total += C[i][j]
    totales_dias.append(total)

# Día con mayor tiempo
max_dia = max(totales_dias)
indice_dia = totales_dias.index(max_dia)

# Resultados finales
print("\nTiempo total por empleado:", totales_empleados)
print("Empleado con mayor tiempo: Empleado", indice_empleado + 1)

print("\nTiempo total por día:", totales_dias)
print("Día con mayor carga:", indice_dia + 1)