class Unidad:
    def __init__(self,id_unidad,serial,modelo,causa_raiz,debug):
        self.id_unidad = id_unidad
        self.serial = serial
        self.modelo = modelo
        self.causa_raiz = causa_raiz
        self.debug = debug

    def ingresar_unidad(self,id_unidad,serial,modelo,causa_raiz,debug):
        self.id_unidad = id_unidad
        self.serial = serial
        self.modelo = modelo
        self.causa_raiz = causa_raiz
        self.debug = debug

    def mostrar_detalles_de_unidad(self):
        print("********************************************")
        print(f"Id: {self.id_unidad}")
        print(f"Numero de serie: {self.serial}")
        print(f"Modelo: {self.modelo}")
        print(f"Causa Raiz: {self.causa_raiz}")
        print(f"Debug: {self.debug}")
        print("*********************************************")

    def buscar_unidad(self,busqueda):
        return(
            str(self.id_unidad) == busqueda
            or
            str(self.serial) == busqueda
        )
    def modificar_detalles_de_unidad(self,opc):
        if opc == 1:
            self.serial = input("Ingrese el numero de serie: ").upper()
        elif opc == 2:
            self.modelo = input("Ingrese el modelo: ").upper()
        elif opc == 3:
            self.causa_raiz = input("Ingrese la causa raiz: ").upper()
        elif opc == 4:
            self.debug = input("Ingrese el debug: ").upper()
        else:
            print("Opcion no valida")
        self.mostrar_detalles_de_unidad()

        if input("Modificar otro atributo?(y/n)").lower() == "y":
            print("OK")
            return 'y'
        else:
            print("Saliendo al menu principal...")
            return 'n'
