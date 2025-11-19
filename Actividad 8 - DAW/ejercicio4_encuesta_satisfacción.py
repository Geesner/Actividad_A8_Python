# ejercicio4_encuesta_satisfacción.py

# Lista de tuplas: (cliente, puntuación, comentario)
respuestas = [
    ("Walter Zambrano", 9, "Me encantó la experiencia de compra."),
    ("Ruth Intriago", 4, "Tuve que esperar mucho tiempo en la fila."),
    ("Zahid Párraga", 10, "El personal fue muy atento y amable."),
    ("Laura Giménez", 3, "El envío llegó en mal estado."),
    ("Juan José", 7, "El servicio fue aceptable, nada de otro mundo."),
    ("Heidy Orellana", 4, "Poco sentido la promoción, Calidad-precio.")
]

def calcular_media_satisfacción():
    if not respuestas:
        print("No hay respuestas para calcular la media.")
        return 0.0

    puntuaciones = [r[1] for r in respuestas]
    media = sum(puntuaciones) / len(puntuaciones)
    print(f"Media de Satisfacción: {media:.2f}")

def listar_comentarios_negativos(umbral=5):
    print(f"\nComentarios Negativos (Puntuación < {umbral}):")
    
    negativos = [r for r in respuestas if r[1] < umbral]
    
    if not negativos:
        print("  (No se encontraron comentarios bajo el umbral.)")
        return
        
    for cliente, puntuación, comentario in negativos:
        print(f"  [{puntuación}/10] {cliente}: '{comentario}'")

# Ejecución: Encuesta de satisfacción
print("\n--- 4. Encuesta de satisfacción ---")
calcular_media_satisfacción()
listar_comentarios_negativos()