# Ronil Alfredo Gomez Palmera
# Grupo:213022_125
# Ingenieria Electronica
# Autoría propia

# Inicio y definición de variables
total_horas = 0
total_edades = 0

cont_deportivo = 0
cont_cultural = 0
cont_noticias = 0
cont_peliculas = 0

cont_pago_mas_50 = 0

# Tenemos el ciclo para 50 personas
for i in range(1, 51):
    print("\nPersona", i)
    
    horas = float(input("Horas de TV por semana: "))
    canal = input("Canal preferido (deportivo/cultural/noticias/peliculas): ").lower()
    paga = input("¿Paga más de 50 mil? (si/no): ").lower()
    edad = int(input("Edad: "))
    
    # Acumuladores
    total_horas += horas
    total_edades += edad
    
    # Contadores de canal
    if canal == "deportivo":
        cont_deportivo += 1
    elif canal == "cultural":
        cont_cultural += 1
    elif canal == "noticias":
        cont_noticias += 1
    elif canal == "peliculas":
        cont_peliculas += 1
    
    # Contador de pago
    if paga == "si":
        cont_pago_mas_50 += 1

# Cálculos finales
promedio_horas = total_horas / 50
promedio_edades = total_edades / 50

# Resultados finales 
print("\nRESULTADOS FINALES")
print("Promedio de horas semanales:", round(promedio_horas, 2))
print("Promedio de edades:", round(promedio_edades, 2))

print("\nPreferencia de canales:")
print("Deportivo:", cont_deportivo)
print("Cultural:", cont_cultural)
print("Noticias:", cont_noticias)
print("Películas:", cont_peliculas)

print("\nPersonas que pagan más de 50 mil:", cont_pago_mas_50)