import folium
from motor_sismico import calcular_distancia, calcular_pga, estimar_mercalli

# 1. Definimos las coordenadas clave
coord_epicentro = [-17.3999, -66.3167]   # Vinto / Quillacollo
coord_centro_cbba = [-17.3935, -66.1568] # Plaza 14 de Septiembre
magnitud_sismo = 7.0

# 2. Creamos el mapa base centrado en Cochabamba (Estilo claro para resaltar los colores)
mapa = folium.Map(location=coord_centro_cbba, zoom_start=11, tiles="cartodbpositron")

# 3. Marcamos el Epicentro con un icono rojo
folium.Marker(
    location=coord_epicentro,
    popup="🚨 EPICENTRO (Falla local)",
    icon=folium.Icon(color="red", icon="info-sign")
).add_to(mapa)

# 4. Marcamos la Plaza Principal con un icono azul
folium.Marker(
    location=coord_centro_cbba,
    popup="📍 Plaza 14 de Septiembre",
    icon=folium.Icon(color="blue", icon="home")
).add_to(mapa)

# 5. Dibujamos los anillos de impacto (Ondas sísmicas)
# Definimos 3 zonas de peligro según la distancia al epicentro
zonas_peligro = [
    {"radio_km": 5, "color": "red", "fill": "#ff0000", "riesgo": "Destrucción Severa"},
    {"radio_km": 15, "color": "orange", "fill": "#ffa500", "riesgo": "Daño Fuerte"},
    {"radio_km": 30, "color": "yellow", "fill": "#ffff00", "riesgo": "Daño Moderado"}
]

for zona in zonas_peligro:
    # Dibujamos el círculo en el mapa (Folium usa metros, por eso multiplicamos por 1000)
    folium.Circle(
        location=coord_epicentro,
        radius=zona["radio_km"] * 1000,
        color=zona["color"],
        fill=True,
        fill_color=zona["fill"],
        fill_opacity=0.2,
        weight=2,
        popup=f"Zona de: {zona['riesgo']}"
    ).add_to(mapa)

# 6. Guardamos el resultado en la carpeta frontend como una página web
ruta_archivo = "frontend/mapa_sismo.html"
mapa.save(ruta_archivo)

print("========================================")
print(f"✅ ¡ÉXITO! Mapa interactivo generado en: {ruta_archivo}")
print("========================================")