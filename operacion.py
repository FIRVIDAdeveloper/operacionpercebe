#En esta operación, desarrlollaremos un script que calcule la decisión que se debe tomar respecto a un cargamento de marisco. 
#La temperatura ideal para conservar el marisco es entre 0 y 3 grados Celsius, como máximo 5 grados Celsius. Si la temperatura es mayor a 5 grados, el marisco debe ser rechazado.
#Por ende, el objetivo del script es valorar las variables recibidas y devolver una decisión basada en la temperatura del cargamento.

import random



#1. DEFINIR LAS VARIABLES
temperatura_cargamento = 2.0  # Temperatura del cargamento en grados Celsius
temperatura_limite = 5.0        # Temperatura límite para aceptar el cargamento en grados Celsius
velocidad_camion = 60      # Velocidad del camión en km/h
distancia_origen = 300      # Distancia desde el origen hasta el destino en km
tiempo_viaje = distancia_origen / velocidad_camion  # Tiempo estimado de viaje en horas
aumento_estandar = 0.5  # Aumento estándar de temperatura por hora en grados Celsius
aumento_ola_calor= 1.0 # Aumento extra de temperatura por hora durante una ola de calor en grados Celsius

#Contador de horas
horas=0

#2. INICIO DE LA OPERACIÓN

print(f"SALIMOS DE VIGO A {temperatura_cargamento}°C, HASTA LLEGAR A MADRID A {distancia_origen} KM")






while distancia_origen > 0:

    #ESPACIO PARA EVENTOS ALEATORIOS
    velocidad_actual= random.randint(40,80)

    if random.random() < 0.2: 
        clima_actual = "🔥 OLA DE CALOR"
        subida_temp = aumento_ola_calor # Usamos el valor alto (1.5)
    else:
        clima_actual = "🌤️ Normal"
        subida_temp = aumento_estandar


    if random.random() < 0.1:
        print("⚠️ EVENTO: REVISIÓN DE CARGAMENTO EN RUTA - RETRASO DE 1 HORA")
        #Simular el retraso de 1 hora
        horas += 1
        temperatura_cargamento += subida_temp

    #Contador de horas
    horas += 1

    #Calcular la temperatura actual del cargamento y posicion.
    distancia_origen = distancia_origen - velocidad_actual
    distancia_para_mostrar = max(0, distancia_origen)
    temperatura_cargamento = temperatura_cargamento + subida_temp

    #Reportar la posición y temperatura actual
    print(f"DESPUÉS DE {horas} HORAS, A {distancia_para_mostrar} KM DE MADRID, LA TEMPERATURA ES DE {temperatura_cargamento}°C")

#3. DEFINIR RESTRICCIONES
    if temperatura_cargamento >= (temperatura_limite -0.5):
        print("Debemos desviarnos a Valladolid para no perder el cargamento.")
        break

#4.FINAL REPORT
    if distancia_origen < velocidad_camion and temperatura_cargamento <= temperatura_limite:
        print("ACEPTAR CARGAMENTO: EL MARISCO LLEGA EN CONDICIONES ÓPTIMAS.")
        print(f"Margen de seguridad: {round(temperatura_limite - temperatura_cargamento, 2)}°C")
        break
