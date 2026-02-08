inventario = [
{"producto": "Cuaderno", "categoria": "Útiles", "stock": 5},
{"producto": "Pluma", "categoria": "Útiles", "stock": 20},
{"producto": "Silla", "categoria": "Muebles", "stock": 2},
{"producto": "Mesa", "categoria": "Muebles", "stock": 0}
]

productos_por_categoria = {}
productos_agotados = set()
productos_bajo_stock = []
total_por_categoria = {}

for item in inventario:
    producto = item["producto"]
    categoria = item["categoria"]
    stock = item["stock"]

    # diccionario categoría -> lista productos
    if categoria not in productos_por_categoria:
        productos_por_categoria[categoria] = []
    productos_por_categoria[categoria].append(producto)

    # conjunto agotados
    if stock == 0:
        productos_agotados.add(producto)

    # tupla stock menor a 5
    if stock < 5:
        productos_bajo_stock.append(producto)

    # total por categoría
    if categoria in total_por_categoria:
        total_por_categoria[categoria] += 1
    else:
        total_por_categoria[categoria] = 1


print("Productos agrupados por categoría:", productos_por_categoria)
print("Productos agotados:", productos_agotados)
print("Productos con stock menor a 5:", tuple(productos_bajo_stock))
print("Total de productos por categoría:", total_por_categoria)
