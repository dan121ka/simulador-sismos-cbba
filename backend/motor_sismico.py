import math
from geopy.distance import geodesic

def calcular_distancia(coord_epicentro, coord_objetivo):
    """
    Calcula la distancia en kilómetros entre dos puntos GPS (Latitud, Longitud)
    """
    return geodesic(coord_epicentro, coord_objetivo).kilometers

def calcular_pga(magnitud, distancia_km):
    """
    Fórmula empírica de Esteva y Rosenblueth para calcular el PGA (cm/s^2).
    A mayor magnitud, mayor PGA. A mayor distancia, menor PGA.
    """
    # Si la distancia es muy cercana a 0, la fijamos en 1 para evitar errores matemáticos
    if distancia_km < 1:
        distancia_km = 1 
        
    # La fórmula matemática: PGA = (2000 * e^(0.8 * M)) / (Distancia + 40)^2
    pga = 2000 * math.exp(0.8 * magnitud) / ((distancia_km + 40) ** 2)
    return pga

def estimar_mercalli(pga):
    """
    Convierte la aceleración del suelo (PGA) en la Escala de Mercalli.
    La magnitud mide la energía, pero Mercalli mide la DESTRUCCIÓN (del I al X).
    """
    if pga < 1.7: return "I - Imperceptible"
    elif pga < 14: return "II a III - Leve (Sentido por pocos)"
    elif pga < 39: return "IV - Moderado (Vibran ventanas)"
    elif pga < 92: return "V - Poco Fuerte (Caen objetos pequeños)"
    elif pga < 180: return "VI - Fuerte (Daños leves en muros)"
    elif pga < 340: return "VII - Muy Fuerte (Grietas en casas normales)"
    elif pga < 650: return "VIII - Destructivo (Daños severos, colapso parcial)"
    elif pga < 1240: return "IX - Muy Destructivo (Colapso general)"
    else: return "X o más - Desastroso (Destrucción total)"

# ==========================================
# ZONA DE PRUEBAS DEL SIMULADOR
# ==========================================
if __name__ == "__main__":
    # Supongamos un fuerte sismo con epicentro cerca de Vinto / Quillacollo
    coord_epicentro = (-17.3999, -66.3167) 
    
    # Queremos saber cómo impactará en la Plaza 14 de Septiembre (Centro de Cochabamba)
    coord_plaza_principal = (-17.3935, -66.1568)
    
    # Configuramos un sismo hipotético de 7.0 grados en la escala de Momento (Mw)
    magnitud_sismo = 7.0  

    # Ejecutamos las 3 funciones del motor
    distancia = calcular_distancia(coord_epicentro, coord_plaza_principal)
    pga_calculado = calcular_pga(magnitud_sismo, distancia)
    intensidad_mercalli = estimar_mercalli(pga_calculado)

    # Imprimimos el reporte en la terminal
    print("========================================")
    print(" 🚨 REPORTE DE SIMULACIÓN SÍSMICA 🚨")
    print("========================================")
    print(f"🔹 Epicentro: Vinto/Quillacollo")
    print(f"🔹 Destino: Plaza 14 de Septiembre (Cbba)")
    print(f"🔹 Magnitud del sismo: {magnitud_sismo} Mw")
    print(f"🔹 Distancia entre puntos: {distancia:.2f} km")
    print(f"🔹 Aceleración del suelo (PGA): {pga_calculado:.2f} cm/s²")
    print(f"💥 Intensidad Estimada (Mercalli): {intensidad_mercalli}")
    print("========================================")