import random

# --- CONFIGURACIÓN DE NEGOCIO ---
NUMERO_SIMULACIONES = 1000  # Vamos a simular 1000 viajes
VALOR_CARGA_MADRID = 50000  # Ganancia si llega bien
VALOR_VENTA_VALLADOLID = 30000 # Ganancia si desviamos
VALOR_BASURA = 0            # Si se pudre

# --- TU MOTOR DE DECISIÓN (Empaquetado en una función) ---
def simular_un_viaje():
    # 1. Variables Iniciales (Se reinician en cada viaje)
    temperatura = 0.5
    distancia = 300
    limite = 5.0
    
    # 2. El Bucle (Tu lógica exacta)
    while distancia > 0:
        
        # A. Clima (Ola de Calor)
        if random.random() < 0.2: 
            subida_temp = 1.0 # Ola de calor
        else:
            subida_temp = 0.5 # Normal

        # B. Evento (Inspección vs Movimiento)
        if random.random() < 0.1:
            # 🛑 INSPECCIÓN
            velocidad = 0 
        else:
            # 🚛 EN RUTA
            velocidad = random.randint(40, 80)

        # C. Físicas
        distancia = distancia - velocidad
        temperatura = temperatura + subida_temp
        
        # D. Restricciones (DECISIÓN DE DESVÍO)
        if temperatura >= (limite - 0.5):
            return "DESVIO" # Cortamos y devolvemos el resultado

        # E. Llegada fallida (se pudrió justo al llegar)
        if distancia <= 0 and temperatura > limite:
            return "FRACASO"

    # Si sale del bucle y todo bien:
    return "EXITO"


# --- EL CEREBRO (Ejecución Masiva) ---
print(f"🔄 Iniciando {NUMERO_SIMULACIONES} simulaciones con tu motor de IA...")

conteo_exitos = 0
conteo_desvios = 0
conteo_fracasos = 0

# BUCLE MAESTRO: Ejecuta tu viaje 1000 veces
for i in range(NUMERO_SIMULACIONES):
    resultado = simular_un_viaje()
    
    if resultado == "EXITO":
        conteo_exitos += 1
    elif resultado == "DESVIO":
        conteo_desvios += 1
    else:
        conteo_fracasos += 1

# --- REPORTE FINANCIERO ---
ingresos_totales = (conteo_exitos * VALOR_CARGA_MADRID) + (conteo_desvios * VALOR_VENTA_VALLADOLID)
ingreso_promedio_por_viaje = ingresos_totales / NUMERO_SIMULACIONES

print("\n📊 ESTADÍSTICAS DE RIESGO:")
print(f"✅ Éxitos (Madrid):     {conteo_exitos} viajes ({(conteo_exitos/NUMERO_SIMULACIONES)*100}%)")
print(f"⚠️ Desvíos (Valladolid): {conteo_desvios} viajes ({(conteo_desvios/NUMERO_SIMULACIONES)*100}%)")
print(f"❌ Pérdidas Totales:    {conteo_fracasos} viajes ({(conteo_fracasos/NUMERO_SIMULACIONES)*100}%)")

print("\n💰 ANÁLISIS ECONÓMICO:")
print(f"Si todo fuera perfecto ganaríamos: {VALOR_CARGA_MADRID}€ por viaje.")
print(f"Pero la realidad media es:         {int(ingreso_promedio_por_viaje)}€ por viaje.")
print(f"Pérdida media por ineficiencia:    {int(VALOR_CARGA_MADRID - ingreso_promedio_por_viaje)}€ por viaje.")
print(f"Beneficios netos esperados:", int(ingreso_promedio_por_viaje - (VALOR_CARGA_MADRID - ingreso_promedio_por_viaje)), "€ por viaje.")

