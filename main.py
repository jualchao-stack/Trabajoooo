import os
import msvcrt
from funciones import *

peliculas = {
    'P101': ['Luz de Otono', 'drama', 110, 'B', 'Espanol', False],
    'P102': ['Noche Neon', 'accion', 125, 'C', 'Ingles', True],
    'P103': ['Planeta Agua', 'documental', 90, 'A', 'Espanol', False],
    'P104': ['Risa Total', 'comedia', 105, 'A', 'Espanol', True],
    'P105': ['Codigo Zero', 'thriller', 118, 'C', 'Ingles', True],
    'P106': ['Viaje Lunar', 'ciencia ficcion', 132, 'B', 'Ingles', False]
}

cartelera = {
    'P101': [5990, 40],
    'P102': [7990, 0],
    'P103': [4990, 25],
    'P104': [6990, 12],
    'P105': [8990, 8],
    'P106': [7490, 3]
}

while True:
    try:
        print("Presione para continuar")
        msvcrt.getch()
        os.system("cls")
        print("""
========== MENU PRINCIPAL ==========
1. Cupos por genero
2. Busqueda de peliculas por rango de precio
3. Actualizar precio de pelicula
4. Agregar pelicula
5. Eliminar pelicula
6. Salir
=====================================""")
        opcion = leer_opcion()

        match opcion:
            case 1:
                genero = input("Ingrese genero a consultar: ")
                cupos_genero(peliculas, cartelera, genero)
            case 2:
                while True:
                    try:
                        p_min = int(input("Ingrese precio minimo: "))
                        p_max = int(input("Ingrese precio maximo: "))
                        break
                    except:
                        print("Debe ingresar valores enteros")
                busqueda_precio(peliculas, cartelera, p_min, p_max)
            case 3:
                respuesta = "s"
                while respuesta == "s":
                    codigo = input("Ingrese codigo de pelicula: ")
                    try:
                        nuevo_precio = int(input("Ingrese nuevo precio: "))
                        if nuevo_precio > 0:
                            if actualizar_precio(cartelera, codigo, nuevo_precio):
                                print("Precio actualizado")
                            else:
                                print("El codigo no existe")
                        else:
                            print("El precio debe ser un entero positivo")
                    except:
                        print("El precio debe ser un entero positivo")
                    respuesta = input("Desea actualizar otro precio (s/n)?: ").lower()
            case 4:
                codigo = input("Ingrese codigo de pelicula: ")
                if not validar_texto(codigo):
                    print("Codigo no valido")
                elif buscar_codigo(cartelera, codigo):
                    print("El codigo ya existe")
                else:
                    titulo = input("Ingrese titulo: ")
                    if not validar_texto(titulo):
                        print("Titulo no valido")
                    else:
                        genero = input("Ingrese genero: ")
                        if not validar_texto(genero):
                            print("Genero no valido")
                        else:
                            try:
                                duracion = int(input("Ingrese duracion (minutos): "))
                                if not validar_entero_positivo(duracion):
                                    print("Duracion no valida")
                                else:
                                    clasificacion = input("Ingrese clasificacion: ")
                                    if not validar_clasificacion(clasificacion):
                                        print("Clasificacion no valida")
                                    else:
                                        idioma = input("Ingrese idioma: ")
                                        if not validar_texto(idioma):
                                            print("Idioma no valido")
                                        else:
                                            entrada_3d = input("Es 3D? (s/n): ").lower()
                                            if not validar_3d(entrada_3d):
                                                print("Dato 3D no valido")
                                            else:
                                                try:
                                                    precio = int(input("Ingrese precio: "))
                                                    if not validar_entero_positivo(precio):
                                                        print("Precio no valido")
                                                    else:
                                                        cupos = int(input("Ingrese cupos: "))
                                                        if not validar_cupos(cupos):
                                                            print("Cupos no validos")
                                                        else:
                                                            if entrada_3d == "s":
                                                                es_3d = True
                                                            else:
                                                                es_3d = False
                                                            if agregar_pelicula(peliculas, cartelera, codigo, titulo, genero, duracion, clasificacion, idioma, es_3d, precio, cupos):
                                                                print("Pelicula agregada")
                                                            else:
                                                                print("El codigo ya existe")
                                                except:
                                                    print("Precio y cupos deben ser enteros")
        
                            except:
                                print("La duracion debe ser un entero")
            case 5:
                codigo = input("Ingrese codigo de pelicula: ")
                if eliminar_pelicula(peliculas, cartelera, codigo):
                    print("Pelicula eliminada")
                else:
                    print("El codigo no existe")
            case 6:
                print("Programa finalizado.")
                break

    except Exception as e:
        print(f"Error {e}")
