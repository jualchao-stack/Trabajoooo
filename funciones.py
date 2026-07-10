def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese opcion: "))
            if opcion >= 1 and opcion <= 6:
                return opcion
            print("Debe seleccionar una opcion valida")
        except:
            print("Debe seleccionar una opcion valida")

def cupos_genero(peliculas, cartelera, genero):
    total = 0
    for codigo, datos in peliculas.items():
        if datos[1].upper() == genero.upper():
            total += cartelera[codigo][1]
    print(f"El total de cupos disponibles es: {total}")

def busqueda_precio(peliculas, cartelera, p_min, p_max):
    lista = []
    for codigo, datos in cartelera.items():
        precio = datos[0]
        cupos = datos[1]
        if precio >= p_min and precio <= p_max and cupos != 0:
            lista.append(f"{peliculas[codigo][0]}--{codigo}")
    lista.sort()
    if len(lista) > 0:
        print(f"Las peliculas encontradas son: {lista}")
    else:
        print("No hay peliculas en ese rango de precios.")

def buscar_codigo(cartelera, codigo):
    for clave in cartelera:
        if clave.upper() == codigo.upper():
            return True
    return False

def obtener_codigo(cartelera, codigo):
    for clave in cartelera:
        if clave.upper() == codigo.upper():
            return clave
    return ""

def actualizar_precio(cartelera, codigo, nuevo_precio):
    if buscar_codigo(cartelera, codigo):
        clave = obtener_codigo(cartelera, codigo)
        cartelera[clave][0] = nuevo_precio
        return True
    return False

def validar_texto(texto):
    if len(texto.strip()) == 0:
        return False
    return True

def validar_entero_positivo(numero):
    if numero > 0:
        return True
    return False

def validar_cupos(numero):
    if numero >= 0:
        return True
    return False

def validar_clasificacion(clasificacion):
    if clasificacion == "A" or clasificacion == "B" or clasificacion == "C":
        return True
    return False

def validar_3d(dato):
    if dato == "s" or dato == "n":
        return True
    return False

def agregar_pelicula(peliculas, cartelera, codigo, titulo, genero, duracion, clasificacion, idioma, es_3d, precio, cupos):
    if buscar_codigo(cartelera, codigo):
        return False
    peliculas[codigo] = [titulo, genero, duracion, clasificacion, idioma, es_3d]
    cartelera[codigo] = [precio, cupos]
    return True

def eliminar_pelicula(peliculas, cartelera, codigo):
    if buscar_codigo(cartelera, codigo):
        clave = obtener_codigo(cartelera, codigo)
        del peliculas[clave]
        del cartelera[clave]
        return True
    return False
