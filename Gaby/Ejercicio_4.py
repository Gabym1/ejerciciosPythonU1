logs = [
("10.0.0.5", "/inicio", "Chrome"),
("10.0.0.8", "/productos", "Firefox"),
("10.0.0.5", "/carrito", "Chrome"),
("10.0.0.12", "/contacto", "Edge"),
("10.0.0.8", "/inicio", "Firefox")
]

urls_por_ip = {}
visitas_por_url = {}
uso_por_navegador = {}
ips_unicas = set()

for registro in logs:
    direccion_ip = registro[0]
    url = registro[1]
    navegador = registro[2]

    ips_unicas.add(direccion_ip)

    # diccionario IP → conjunto de URLs
    if direccion_ip not in urls_por_ip:
        urls_por_ip[direccion_ip] = set()
    urls_por_ip[direccion_ip].add(url)

    # contar visitas por URL
    if url in visitas_por_url:
        visitas_por_url[url] += 1
    else:
        visitas_por_url[url] = 1

    # contar navegadores
    if navegador in uso_por_navegador:
        uso_por_navegador[navegador] += 1
    else:
        uso_por_navegador[navegador] = 1


navegador_mas_usado = max(uso_por_navegador, key=uso_por_navegador.get)


print("URLs visitadas por cada IP:", urls_por_ip)
print("Cantidad de visitas por URL:", visitas_por_url)
print("Navegador más utilizado:", navegador_mas_usado)
print("Lista ordenada de IPs únicas:", sorted(ips_unicas))
