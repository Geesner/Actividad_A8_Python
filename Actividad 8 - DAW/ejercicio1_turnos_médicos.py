# ejercicio1_turnos_médicos.py

pacientes_en_espera = []

def agregar_paciente(nombre, edad, especialidad):
    paciente = (nombre, edad, especialidad) 
    pacientes_en_espera.append(paciente) 

def atender_paciente():
    if pacientes_en_espera:
        paciente_atendido = pacientes_en_espera.pop(0) 
        print(f"Atendido: {paciente_atendido[0]} - Edad: {paciente_atendido[1]} - Especialidad: {paciente_atendido[2]}")
    else:
        print("No hay pacientes en espera.")

def mostrar_espera():
    print("\nPacientes en Espera:")
    for i, paciente in enumerate(pacientes_en_espera):
        print(f"  Turno {i+1}: {paciente[0]} - {paciente[1]} años ({paciente[2]})") 

# Ejecución: Desarrollar un sistema de turnos médicos
print("--- 1. Desarrollar un sistema de turnos médicos ---")

# Se agregan 5 pacientes
agregar_paciente("Walter Zambrano", 35, "Dermatología")
agregar_paciente("Ruth Intriago", 62, "Cardiología")
agregar_paciente("Zahid Párraga", 22, "Pediatría")
agregar_paciente("Laura Giménez", 25, "Obstetricia")
agregar_paciente("Juan José", 28, "Medicina Familiar")

# Muestra la cola inicial
mostrar_espera()

# Simula la atención del primer paciente
atender_paciente()

# Muestra los pacientes en espera
mostrar_espera() 