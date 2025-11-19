# ejercicio2_control_asistencia.py

asistentes_unicos = set()
registro_horas = {}

def registrar_asistencia(nombre, hora_ingreso):
    if nombre in asistentes_unicos:
        print(f"Registro Duplicado: {nombre} ya estaba registrado a las {registro_horas[nombre]}.")
        return

    asistentes_unicos.add(nombre)
    registro_horas[nombre] = hora_ingreso
    print(f"Registro Correcto: {nombre} a las {hora_ingreso}.")

def verificar_asistencia(nombre):
    if nombre in asistentes_unicos:
        print(f"Asistió: {nombre}, si se encuentra.")
    else:
        print(f"No Asistió: {nombre}, no se encuentra.")

def total_asistentes():
    total = len(asistentes_unicos)
    print(f"Total Asistentes Únicos: {total}")

# Ejecución: Control de asistencia sin duplicados
print("\n--- 2. Control de asistencia sin duplicados ---")

# Registro de Asistencias e Intento de Duplicado
registrar_asistencia("Walter Zambrano", "08:00")
registrar_asistencia("Ruth Intriago", "08:05")
registrar_asistencia("Walter Zambrano", "08:15") # Intento duplicado
registrar_asistencia("Zahid Párraga", "08:20")
registrar_asistencia("Laura Giménez", "08:25")
registrar_asistencia("Juan José", "08:30")

# Verificación
total_asistentes()
verificar_asistencia("Zahid Párraga")
verificar_asistencia("Heidy Orellana")