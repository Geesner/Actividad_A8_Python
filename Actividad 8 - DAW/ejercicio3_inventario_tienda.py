# ejercicio3_inventario_tienda.py

inventario = { 
    "Resmas de Papel (NORMA)": 25,  
    "Lapiceros (BIC)": 30,           
    "Calculadoras (CASIO)": 10,        
    "Cuadernos (ESTILO)": 40,          
    "Mochilas (TOTTO)": 20           
}
productos_agotados = set() 

def vender_producto(nombre, cantidad):
    if nombre not in inventario:
        print(f"Error: Producto '{nombre}' no se encuentra en el inventario.")
        return

    if inventario[nombre] >= cantidad:
        inventario[nombre] -= cantidad
        print(f"Venta Exitosa: {cantidad} unidades de {nombre}. Stock restante: {inventario[nombre]}")

        if inventario[nombre] == 0:
            productos_agotados.add(nombre)
            print(f"  --> ¡Alerta! Producto {nombre} AGOTADO.")
        elif nombre in productos_agotados:
            productos_agotados.remove(nombre)
    else:
        print(f"Stock Insuficiente para {nombre}. Solo quedan {inventario[nombre]} unidades.")

def mostrar_inventario():
    print("\nINVENTARIO ACTUALIZADO:")
    for producto, cantidad in inventario.items():
        estado = " (AGOTADO)" if producto in productos_agotados else ""
        print(f"  {producto}: {cantidad}{estado}")
        
    productos_str = ', '.join(productos_agotados)
    print(f"PRODUCTOS AGOTADOS: {productos_str}.")

# Ejecución: Inventario de tienda
print("\n--- 3. Inventario de tienda ---")

# Ventas que Agotan el stock
vender_producto("Calculadoras (CASIO)", 10) 
vender_producto("Mochilas (TOTTO)", 20)      

# Otras ventas y pruebas de lógica
vender_producto("Resmas de Papel (NORMA)", 15)
vender_producto("Cuadernos (ESTILO)", 50) 
vender_producto("Lapiceros (BIC)", 25)

mostrar_inventario()