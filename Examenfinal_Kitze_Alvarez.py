#EXAMEN FINAL - PROGRAMACIÓN
#Estudiante: Kitzell Alvarez Castro

import json
import pyodbc
import math
import os

class LectorJSON:
    
    def __init__(self, archivo):
        #inicializa el archivo a procesar
        self.__archivo = archivo
        self.__data = None
    
    def leer_estudiantes(self):
        try:
            with open(self.__archivo, "r", encoding="utf-8") as f:
                self.__data = json.load(f)
            
            print("\n" + "="*60)
            print("LISTA COMPLETA DE ESTUDIANTES")
            print("="*60)
            
            for i, estudiante in enumerate(self.__data["estudiantes"], 1):
                print(f"{i:2d}. {estudiante['nombre']} {estudiante['apellido']}")
                print(f"    Consecutivo: {estudiante['consecutivo']}")
                print(f"    Base de datos: {estudiante['bd']}")
                print(f"    Misión: {estudiante['mision']}")
                print("-" * 50)
                
        except FileNotFoundError:
            raise ValueError(f"Error: No se encontró el archivo '{self.__archivo}'")
        except json.JSONDecodeError as e:
            raise ValueError(f"Error: El archivo '{self.__archivo}' no es un JSON válido: {e}")
        except Exception as e:
            raise ValueError(f"Error inesperado al leer el archivo: {e}")
    
    def buscar_estudiante_especifico(self):
        #Método que busca mi nombre y lo arregla
        if not self.__data:
            raise ValueError("Error: Primero debe leer el archivo JSON con leer_estudiantes().")
       
        nombre_buscar = "K1TZ3LL @L3X@NDR@"
        
        for estudiante in self.__data["estudiantes"]:
            if nombre_buscar in estudiante["nombre"]:
                consecutivo = estudiante["consecutivo"]
                bd = estudiante["bd"]
                nombre_original = estudiante["nombre"]
                apellido_original = estudiante["apellido"]
                
                # Arreglar el nombre
                nombre_arreglado = self.__arreglar_nombre(nombre_original, apellido_original)
                
                return consecutivo, bd, nombre_arreglado
        
        raise ValueError("Error: No se encontró a Kitzell Alexandra Alvarez Castro en la base de datos.")
    
    def __arreglar_nombre(self, nombre_original, apellido_original):
        #Reemplaza números y símbolos por letras correctas y convierte a formato título.
       
        # Arreglar el nombre
        nombre_arreglado = nombre_original.replace("0", "o").replace("1", "i").replace("3", "e")
        nombre_arreglado = nombre_arreglado.replace("@", "a").replace("Z", "z")
        
        # Arreglar el apellido
        apellido_arreglado = apellido_original.replace("0", "o").replace("1", "i").replace("3", "e")
        apellido_arreglado = apellido_arreglado.replace("@", "a").replace("Z", "z")
        
        # Limpiar espacios extra
        nombre_arreglado = " ".join(nombre_arreglado.split())
        apellido_arreglado = " ".join(apellido_arreglado.split())
        
        # Convertir todo a minúsculas 
        nombre_completo = f"{nombre_arreglado} {apellido_arreglado}"
        return nombre_completo.lower().title()
    
    def filtrar_por_nombre(self, nombre):
        #Método de filtro 
        if not self.__data:
            raise ValueError("Error: Primero debe leer el archivo JSON con leer_estudiantes().")
        
        nombre_buscar = nombre.upper().strip()
        
        for estudiante in self.__data["estudiantes"]:
            if nombre_buscar in estudiante["nombre"].upper():
                consecutivo = estudiante["consecutivo"]
                bd = estudiante["bd"]
                return consecutivo, bd
        
        raise ValueError(f"Error: No se encontró ningún estudiante con el nombre '{nombre}'")


def funcion_matematica(n):
    #Aplica la operación matemática f(n) = (n mod 42) + 1 // para obtener un valor entre 1 y 42.
    
    try:
        resultado = (n % 42) + 1
        return resultado
    except Exception as e:
        raise ValueError(f"Error en el cálculo matemático: {e}")


def crear_base_datos():
    #Crea la base de datos en SQL Server Express.
    
    try:
        # conexión para SQL
        server = "DESKTOP-K64T2VP\\SQLEXPRESS"
        connection_string = f"DRIVER={{ODBC Driver 17 for SQL Server}};SERVER={server};Trusted_Connection=yes;"
        
        # Intentar conectar
        conexion = pyodbc.connect(connection_string)
        cursor = conexion.cursor()
        
        # Crear base de datos si no existe
        cursor.execute("IF NOT EXISTS (SELECT * FROM sys.databases WHERE name = 'ExamenFinal') CREATE DATABASE ExamenFinal")
        conexion.commit()
        
        # Cambiar a la base de datos ExamenFinal
        conexion.close()
        connection_string_db = f"DRIVER={{ODBC Driver 17 for SQL Server}};SERVER={server};DATABASE=ExamenFinal;Trusted_Connection=yes;"
        conexion = pyodbc.connect(connection_string_db)
        cursor = conexion.cursor()
        
        # Crear tabla ExamenFinal_query
        cursor.execute("""
            IF NOT EXISTS (SELECT * FROM sysobjects WHERE name='ExamenFinal_query' AND xtype='U')
            CREATE TABLE ExamenFinal_query (
                id INT PRIMARY KEY IDENTITY(1,1),
                frase NVARCHAR(MAX) NOT NULL
            )
        """)
        
        conexion.commit()
        conexion.close()
        print("Base de datos 'ExamenFinal' creada exitosamente en SQL Server Express")
        print("Tabla 'ExamenFinal_query' creada. Por favor, inserte las frases manualmente en SQL Server.")
        
    except Exception as e:
        raise ValueError(f"Error al crear la base de datos: {e}")


def obtener_frases_de_bd():

    try:
        # Cadena de conexión para SQL Server Express
        server = "DESKTOP-K64T2VP\\SQLEXPRESS"
        connection_string = f"DRIVER={{ODBC Driver 17 for SQL Server}};SERVER={server};DATABASE=ExamenFinal;Trusted_Connection=yes;"
        
        conexion = pyodbc.connect(connection_string)
        cursor = conexion.cursor()
        
        # Verificar si hay frases en la tabla
        cursor.execute("SELECT COUNT(*) FROM ExamenFinal_query")
        count = cursor.fetchone()[0]
        
        if count == 0:
            print("No hay frases en la base de datos. Por favor, inserte algunas frases primero.")
            return False
        
        print(f"Se encontraron {count} frases en la base de datos.")
        return True
        
    except Exception as e:
        print(f"Error al verificar frases en la base de datos: {e}")
        return False
    finally:
        if 'conexion' in locals():
            conexion.close()


def consultar_bd(bd, pk):
    try:
        # Cadena de conexión para SQL Server Express
        server = "DESKTOP-K64T2VP\\SQLEXPRESS"
        connection_string = f"DRIVER={{ODBC Driver 17 for SQL Server}};SERVER={server};DATABASE=ExamenFinal;Trusted_Connection=yes;"
        
        conexion = pyodbc.connect(connection_string)
        cursor = conexion.cursor()
        
        cursor.execute("SELECT frase FROM ExamenFinal_query WHERE id = ?", (pk,))
        fila = cursor.fetchone()
        
        conexion.close()
        
        if fila:
            return fila[0]
        else:
            raise ValueError(f"No se encontró la frase con el ID {pk} en la base de datos.")
            
    except Exception as e:
        raise ValueError(f"Error en la consulta a la base de datos: {e}")


class Mision:
    
    def __init__(self, frase):
        #Constructor que recibe la frase a procesar
        self.__frase = frase
        self.__funciones_usadas = []
    
    def mision_1_limpiar_caracteres(self):
        #Misión 1: Eliminar caracteres especiales al inicio y al final
    
        frase_original = self.__frase
        
        # Eliminar caracteres especiales al inicio
        while self.__frase and not self.__frase[0].isalnum() and self.__frase[0] != ' ':
            self.__frase = self.__frase[1:]
            self.__funciones_usadas.append("slice[1:]")
        
        # Eliminar caracteres especiales al final
        while self.__frase and not self.__frase[-1].isalnum() and self.__frase[-1] != ' ':
            self.__frase = self.__frase[:-1]
            self.__funciones_usadas.append("slice[:-1]")
        
        if frase_original != self.__frase:
            self.__funciones_usadas.append("isalnum()")
    
    def mision_2_reemplazar_guiones(self):
        #Misión 2: Reemplazar guiones por espacios
        if '-' in self.__frase:
            self.__frase = self.__frase.replace('-', ' ')
            self.__funciones_usadas.append("replace('-', ' ')")
    
    def mision_3_normalizar_texto(self):
        #Misión 3: Normalizar el texto (capitalizar primera letra, normalizar espacios)
    
        # Normalizar espacios múltiples
        if '  ' in self.__frase:
            self.__frase = ' '.join(self.__frase.split())
            self.__funciones_usadas.append("split() y join()")
        
        # Capitalizar primera letra
        if self.__frase and self.__frase[0].islower():
            self.__frase = self.__frase[0].upper() + self.__frase[1:]
            self.__funciones_usadas.append("upper() y concatenación")
    
    def resolver(self):
        #Ejecuta las tres misiones en secuencia y retorna
        
        try:
            print(f"\nFRASE ORIGINAL: '{self.__frase}'")
            
            self.mision_1_limpiar_caracteres()
            print(f"Después de Misión 1: '{self.__frase}'")
            
            self.mision_2_reemplazar_guiones()
            print(f"Después de Misión 2: '{self.__frase}'")
            
            self.mision_3_normalizar_texto()
            print(f"Después de Misión 3: '{self.__frase}'")
            
            return self.__frase, self.__funciones_usadas
            
        except Exception as e:
            raise ValueError(f"Error durante la resolución de misiones: {e}")


def mostrar_menu():
    """Muestra el menú principal del programa"""
    print("\n" + "="*60)
    print("EXAMEN FINAL - RESOLUCIÓN DE ACERTIJO")
    print("="*60)
    print("1. Ver lista completa de estudiantes")
    print("2. Buscar a Kitzell Alexandra Alvarez Castro y resolver acertijo")
    print("3. Crear/Recrear base de datos en SQL Server")
    print("4. Verificar frases en la base de datos")
    print("5. Salir")
    print("="*60)


def main():
    """Función principal del programa"""
    try:
        print("Iniciando programa del Examen Final...")
        print("Conectando a SQL Server Express: DESKTOP-K64T2VP\\SQLEXPRESS")
        
        # Verificar que existe el archivo JSON
        if not os.path.exists("archivo1.json"):
            print("Error: No se encontró el archivo 'archivo1.json'")
            return
        
        lector = LectorJSON("archivo1.json")
        
        while True:
            mostrar_menu()
            opcion = input("\nSeleccione una opción (1-5): ").strip()
            
            if opcion == "1":
                print("\n" + "="*60)
                lector.leer_estudiantes()
                
            elif opcion == "2":
                print("\n" + "="*60)
                print("BÚSQUEDA DE KITZELL ALEXANDRA ALVAREZ CASTRO Y RESOLUCIÓN DE ACERTIJO")
                print("="*60)
                
                try:
                    # Verificar que hay frases en la base de datos
                    if not obtener_frases_de_bd():
                        print("No se puede continuar sin frases en la base de datos.")
                        continue
                    
                    # Buscar estudiante específico
                    consecutivo, bd, nombre_arreglado = lector.buscar_estudiante_especifico()
                    print(f"\nEstudiante encontrado:")
                    print(f"   Nombre original en JSON: K1TZ3LL @L3X@NDR@ @LV@R3Z C@STR0")
                    print(f"   Nombre arreglado: {nombre_arreglado}")
                    print(f"   Consecutivo: {consecutivo}")
                    print(f"   Base de datos: {bd}")
                    
                    # Aplicar función matemática
                    pk = funcion_matematica(consecutivo)
                    print(f"\nCálculo matemático:")
                    print(f"   f({consecutivo}) = ({consecutivo} mod 42) + 1 = {pk}")
                    
                    # Consultar base de datos
                    frase = consultar_bd(bd, pk)
                    print(f"\nFrase obtenida de la base de datos:")
                    print(f"   ID: {pk}")
                    
                    # Resolver acertijo
                    print(f"\nRESOLVIENDO ACERTIJO...")
                    mision = Mision(frase)
                    frase_final, funciones = mision.resolver()
                    
                    print(f"\n" + "="*60)
                    print("RESULTADO FINAL")
                    print("="*60)
                    print(f"Frase corregida: '{frase_final}'")
                    print(f"Funciones de cadena utilizadas:")
                    for i, funcion in enumerate(funciones, 1):
                        print(f"   {i}. {funcion}")
                    print("="*60)
                    
                except ValueError as e:
                    print(f"\n{e}")
                except Exception as e:
                    print(f"\nError inesperado: {e}")
                
            elif opcion == "3":
                print("\n" + "="*60)
                print("CREACIÓN DE BASE DE DATOS EN SQL SERVER EXPRESS")
                print("="*60)
                try:
                    crear_base_datos()
                except ValueError as e:
                    print(f"\n{e}")
                
            elif opcion == "4":
                print("\n" + "="*60)
                print("VERIFICACIÓN DE FRASES EN LA BASE DE DATOS")
                print("="*60)
                try:
                    obtener_frases_de_bd()
                except Exception as e:
                    print(f"\nError: {e}")
                
            elif opcion == "5":
                print("\nGracias por toda su ayuda en el curso!")
                print("Saliendo del programa...")
                break
                
            else:
                print("\nOpción no válida. Por favor, seleccione 1, 2, 3, 4 o 5.")
                
    except Exception as e:
        print(f"\nError crítico del programa: {e}")
        print("Por favor, verifique que SQL Server Express esté ejecutándose y que pyodbc esté instalado.")


if __name__ == "__main__":
    main() 