#Inicio------------------------------------------------------
from unidad import Unidad
print("Bienvenido!")
# Variables de conteo o listas
conteo_ids = 0
unidades =[]

def ingresar():
    id = conteo_ids+1
    serial = str(input("Ingresa el numero de serie de la unidad: ")).upper()
    modelo = str(input("Ingresa el modelo de la unidad: ")).upper()
    causa_raiz = str(input("Ingresa el causa raiz de la unidad: ")).upper()
    debug = str(input("Ingresa el debug de la unidad: ")).upper()

    nueva_unidad = Unidad(id,serial,modelo,causa_raiz,debug)
    unidades.append(nueva_unidad)
    nueva_unidad.mostrar_detalles_de_unidad()

def buscar_unidad(ref):
    for unidad in unidades:
        if unidad.buscar_unidad(ref):
            print("Unidad Encontrada!")
            unidad.mostrar_detalles_de_unidad()
            break
def modificar_unidad(ref):
    for unidad in unidades:
        if unidad.buscar_unidad(ref):
            while True:
                unidad.mostrar_detalles_de_unidad()
                opc = int(input("1-Serial\n2-Modelo\n3-Causa raiz\n4-Debug\nIngresar opcion de modificacion: "))
                if unidad.modificar_detalles_de_unidad(opc) == 'y':
                    print("Modificando unidad...")
                else:
                    print("")
                    break

#leer archivos
while True:
    print("*---------------------------------------------*")
    print("Por favor. Selecciona una opcion")
    opc = int(input("1-Ingresar unidad\n2-Detalles de unidad\n3-Modificar unidad\n4-Lista de unidades\n0-Salir\n*---------------------------------------------*\n"))
    if opc == 1:# INGRESAR UNIDAD ------------------------------------------
        print("Ingresando unidad...")
        while True:
            ingresar()
            supopc = input("Los datos ingresados son correctos?(y/n): ").lower()
            if supopc == "n":
                print("Corregiendo...")
                modificar_unidad(str(conteo_ids+1))
                print("Unidad agregada exitosamente!")
                break
            #Modificarunidad(idreciente) - funcion local
            elif supopc == "y":
                print("Unidad agregada exitosamente!")
                conteo_ids += 1
                break
            else:
                print("Opcion no valida")
    elif opc == 2: # DETALLES DE UNIDAD -----------------------------------------
        busqueda = input("ingresa id o numero de serie de la unidad: ").upper()
        print(f"Buscando: {busqueda}")
        buscar_unidad(busqueda)
    elif opc == 3:# MODIFICAR UNIDAD -------------------------------------------
        Unidad = input("ingresa id o numero de serie unidad a modificar: ").upper()
        print(f"Modificando: {Unidad}")
        modificar_unidad(Unidad)
    elif opc == 4: # LISTA DE UNIDADES -----------------------------------------
        print("Mostrando unidades...")
    elif opc == 0:
        print("Guardando datos de unidades...")
        #Guardar en archivos
        print("Saliendo...")
        break
    else:
        print("Opcion no valida")





