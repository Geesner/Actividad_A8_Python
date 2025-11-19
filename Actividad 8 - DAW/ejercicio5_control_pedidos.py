# ejercicio5_control_pedidos.py

pedidos_activos = [] 

def agregar_pedido(mesa, platos, total):
    pedido = {
        "mesa": mesa,
        "platos": platos,
        "total": total
    }
    pedidos_activos.append(pedido)

def marcar_entregado(mesa):
    global pedidos_activos
    pedidos_antes = len(pedidos_activos)
    
    pedidos_activos = [p for p in pedidos_activos if p["mesa"] != mesa]
    
    if len(pedidos_activos) < pedidos_antes:
        print(f"Entregado: Todos los pedidos de la Mesa {mesa} eliminados.")
    else:
        print(f"No Entregado: No hay pedidos activos para la Mesa {mesa}.")

def mostrar_pedidos_pendientes():
    print("\nPedidos Pendientes:")
    if pedidos_activos:
        for i, pedido in enumerate(pedidos_activos):
            platos_str = ", ".join(pedido["platos"])
            print(f"  {i+1}. Mesa {pedido['mesa']} | Platos: {platos_str} | Total: ${pedido['total']:.2f}")
    else:
        print("  (Lista de pedidos vacía)")

# Ejecución: Control de pedidos de restaurante
print("\n--- 5. Control de pedidos de restaurante ---")

# Agregar los 6 pedidos
agregar_pedido(3, ["Carne Apanada", "Cola"], 6.95)
agregar_pedido(2, ["Caldo de Gallina", "Jugo de Naranja"], 5.75) # Primer pedido de la Mesa 2
agregar_pedido(5, ["Guatita", "Jugo de Sandia"], 4.50)
agregar_pedido(2, ["Postre de la Casa"], 6.50) # Segundo pedido de la Mesa 2
agregar_pedido(4, ["Empanadas Mixta"], 7.20)
agregar_pedido(1, ["Pizza Mediana"], 12.00)

print("--- Se agregaron 6 pedidos ---")
mostrar_pedidos_pendientes()

# Marcar como entregado los pedido de la Mesa 2
marcar_entregado(2) 

# Mostrar la lista restante
mostrar_pedidos_pendientes()