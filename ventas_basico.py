import csv

archivo_ventas = "ventas.csv"

# Variables para totales
total_ventas_f1 = 0
total_ventas_f2 = 0

# Abrimos el archivo CSV
with open(archivo_ventas, newline='', encoding='utf-8-sig') as archivo:
    lector = csv.reader(archivo, delimiter=';')
    filas = list(lector)

# ========== BLOQUE F1 ==========
fila_productos_f1 = filas[0]
fila_cantidades_f1 = filas[1]
fila_precios_f1 = filas[2]
fila_iva_f1 = filas[3]
fila_totales_f1 = filas[4]

print("----- Ventas F1 -----")
i = 1
while i < len(fila_productos_f1):
    producto = fila_productos_f1[i].strip()
    cantidad_str = fila_cantidades_f1[i].replace('$', '').replace('.', '').strip()
    precio_str = fila_precios_f1[i].replace('$', '').replace('.', '').strip()
    iva_str = fila_iva_f1[i].replace('$', '').replace('.', '').strip()
    total_str = fila_totales_f1[i].replace('$', '').replace('.', '').strip()

    if cantidad_str != '' and precio_str != '' and total_str != '':
        try:
            cantidad = int(cantidad_str)
            precio = int(precio_str)
            iva = int(iva_str) if iva_str != '' else 0
            total = int(total_str)

            if cantidad > 0 and precio > 0:
                print(f"{producto}: {cantidad} x {precio} + IVA {iva} = Total: {total}")
                total_ventas_f1 += total
        except:
            print(f"[!] Error al procesar el producto: {producto}")
    else:
        print(f"[!] Datos incompletos para: {producto}")
    i += 1

# ========== BLOQUE F2 ==========
fila_productos_f2 = filas[5]
fila_cantidades_f2 = filas[6]
fila_precios_f2 = filas[7]
fila_iva_f2 = filas[8]
fila_totales_f2 = filas[9]

print("\n----- Ventas F2 -----")
j = 1
while j < len(fila_productos_f2):
    producto = fila_productos_f2[j].strip()
    cantidad_str = fila_cantidades_f2[j].replace('$', '').replace('.', '').strip()
    precio_str = fila_precios_f2[j].replace('$', '').replace('.', '').strip()
    iva_str = fila_iva_f2[j].replace('$', '').replace('.', '').strip()
    total_str = fila_totales_f2[j].replace('$', '').replace('.', '').strip()

    if cantidad_str != '' and precio_str != '' and total_str != '':
        try:
            cantidad = int(cantidad_str)
            precio = int(precio_str)
            iva = int(iva_str) if iva_str != '' else 0
            total = int(total_str)

            if cantidad > 0 and precio > 0:
                print(f"{producto}: {cantidad} x {precio} + IVA {iva} = Total: {total}")
                total_ventas_f2 += total
        except:
            print(f"[!] Error al procesar el producto: {producto}")
    else:
        print(f"[!] Datos incompletos para: {producto}")
    j += 1

# ========== RESULTADOS FINALES ==========
total_general = total_ventas_f1 + total_ventas_f2

print("\n==============================")
print(f"Total de ventas F1: ${total_ventas_f1}")
print(f"Total de ventas F2: ${total_ventas_f2}")
print(f"Total general:      ${total_general}")
print("==============================")