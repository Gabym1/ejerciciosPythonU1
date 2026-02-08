compras_tienda = [
("Aby", "Pan", 3, 25),
("Sayuri", "Leche", 2, 30),
("Liz", "Huevos", 1, 50),
("Vicente", "Tocino", 5, 25),
("Omar", "Queso", 2, 25)
]

total_por_cliente = {}
productos_unicos = set()
ingreso_total_tienda = 0

for compra in compras_tienda:
    nombre_cliente = compra[0]
    nombre_producto = compra[1]
    cantidad_comprada = compra[2]
    precio_unitario = compra[3]

    subtotal = cantidad_comprada * precio_unitario
    ingreso_total_tienda += subtotal

    productos_unicos.add(nombre_producto)

    if nombre_cliente in total_por_cliente:
        total_por_cliente[nombre_cliente] += subtotal
    else:
        total_por_cliente[nombre_cliente] = subtotal


cliente_mayor_gasto = ""
monto_mayor = 0

for cliente in total_por_cliente:
    if total_por_cliente[cliente] > monto_mayor:
        monto_mayor = total_por_cliente[cliente]
        cliente_mayor_gasto = cliente



print("Total gastado por cada cliente:", total_por_cliente)
print("Productos únicos comprados:", productos_unicos)
print("Ingreso total de la tienda:", ingreso_total_tienda)
print("Cliente con mayor gasto:", cliente_mayor_gasto, "con $", monto_mayor)
