"""
CONTADOR DE FRECUENCIA DE PALABRAS
Universidad Don Bosco - Programación con Estructuras de Datos
Estructura: HashMap (Diccionario en Python)

Este programa analiza un texto y cuenta la frecuencia de cada palabra
utilizando un HashMap para demostrar su eficiencia O(1) en búsqueda e inserción.
"""

import re
from collections import defaultdict

class ContadorPalabras:
    """
    Clase que implementa un contador de frecuencia de palabras usando HashMap
    """
    
    def __init__(self):
        # HashMap para almacenar palabra -> frecuencia
        # En Python, los diccionarios son implementaciones de tablas hash
        self.frecuencias = {}
    
    def procesar_texto(self, texto):
        """
        Procesa el texto y cuenta la frecuencia de cada palabra
        
        Complejidad temporal: O(n) donde n es el número de palabras
        La inserción/búsqueda en el HashMap es O(1)
        """
        # Convertir a minúsculas y dividir en palabras
        # Eliminar signos de puntuación usando regex
        palabras = re.findall(r'\b[a-záéíóúñü]+\b', texto.lower())
        
        # Contar frecuencias usando HashMap
        for palabra in palabras:
            if palabra in self.frecuencias:
                self.frecuencias[palabra] += 1  # O(1) - Búsqueda y actualización
            else:
                self.frecuencias[palabra] = 1   # O(1) - Inserción
        
        return len(palabras)  # Total de palabras procesadas
    
    def obtener_top_palabras(self, n=10):
        """
        Retorna las n palabras más frecuentes
        
        Complejidad: O(k log k) donde k es el número de palabras únicas
        """
        # Ordenar por frecuencia (de mayor a menor)
        top_palabras = sorted(self.frecuencias.items(), 
                             key=lambda x: x[1], 
                             reverse=True)
        return top_palabras[:n]
    
    def buscar_palabra(self, palabra):
        """
        Busca una palabra específica en el HashMap
        
        Complejidad: O(1) - Esta es la ventaja principal del HashMap
        """
        palabra = palabra.lower()
        return self.frecuencias.get(palabra, 0)
    
    def obtener_estadisticas(self):
        """
        Retorna estadísticas generales del análisis
        """
        if not self.frecuencias:
            return None
        
        total_palabras_unicas = len(self.frecuencias)
        total_palabras = sum(self.frecuencias.values())
        palabra_mas_frecuente = max(self.frecuencias.items(), key=lambda x: x[1])
        
        return {
            'palabras_unicas': total_palabras_unicas,
            'total_palabras': total_palabras,
            'palabra_mas_frecuente': palabra_mas_frecuente
        }
    
    def mostrar_resultados(self):
        """
        Muestra los resultados del análisis de forma legible
        """
        print("\n" + "="*60)
        print("ANÁLISIS DE FRECUENCIA DE PALABRAS")
        print("="*60)
        
        # Estadísticas generales
        stats = self.obtener_estadisticas()
        if stats:
            print(f"\n📊 ESTADÍSTICAS GENERALES:")
            print(f"   • Total de palabras: {stats['total_palabras']}")
            print(f"   • Palabras únicas: {stats['palabras_unicas']}")
            print(f"   • Palabra más frecuente: '{stats['palabra_mas_frecuente'][0]}' "
                  f"({stats['palabra_mas_frecuente'][1]} veces)")
        
        # Top 10 palabras más frecuentes
        print(f"\n🏆 TOP 10 PALABRAS MÁS FRECUENTES:")
        print(f"   {'Posición':<10} {'Palabra':<20} {'Frecuencia':<10}")
        print(f"   {'-'*10} {'-'*20} {'-'*10}")
        
        for i, (palabra, freq) in enumerate(self.obtener_top_palabras(10), 1):
            barra = "█" * (freq // max(1, max(self.frecuencias.values()) // 20))
            print(f"   {i:<10} {palabra:<20} {freq:<10} {barra}")
        
        print("="*60)


def menu_principal():
    """
    Menú interactivo para el usuario
    """
    contador = ContadorPalabras()
    
    while True:
        print("\n" + "="*60)
        print("CONTADOR DE FRECUENCIA DE PALABRAS - HASH TABLE")
        print("="*60)
        print("1. Analizar texto desde archivo")
        print("2. Analizar texto ingresado manualmente")
        print("3. Buscar frecuencia de una palabra específica")
        print("4. Mostrar resultados completos")
        print("5. Analizar texto de ejemplo")
        print("6. Salir")
        print("="*60)
        
        opcion = input("\nSeleccione una opción (1-6): ")
        
        if opcion == "1":
            nombre_archivo = input("Ingrese el nombre del archivo: ")
            try:
                with open(nombre_archivo, 'r', encoding='utf-8') as archivo:
                    texto = archivo.read()
                    total = contador.procesar_texto(texto)
                    print(f"\n✓ Archivo procesado exitosamente.")
                    print(f"✓ Total de palabras analizadas: {total}")
                    contador.mostrar_resultados()
            except FileNotFoundError:
                print(f"\n✗ Error: El archivo '{nombre_archivo}' no existe.")
            except Exception as e:
                print(f"\n✗ Error al leer el archivo: {e}")
        
        elif opcion == "2":
            print("\nIngrese el texto a analizar (presione Enter dos veces para finalizar):")
            lineas = []
            while True:
                linea = input()
                if linea == "":
                    break
                lineas.append(linea)
            
            if lineas:
                texto = " ".join(lineas)
                total = contador.procesar_texto(texto)
                print(f"\n✓ Texto procesado exitosamente.")
                print(f"✓ Total de palabras analizadas: {total}")
                contador.mostrar_resultados()
            else:
                print("\n✗ No se ingresó ningún texto.")
        
        elif opcion == "3":
            if not contador.frecuencias:
                print("\n✗ Primero debe analizar un texto.")
            else:
                palabra = input("\nIngrese la palabra a buscar: ")
                frecuencia = contador.buscar_palabra(palabra)
                if frecuencia > 0:
                    print(f"\n✓ La palabra '{palabra}' apareció {frecuencia} veces.")
                else:
                    print(f"\n✗ La palabra '{palabra}' no se encontró en el texto.")
        
        elif opcion == "4":
            if not contador.frecuencias:
                print("\n✗ Primero debe analizar un texto.")
            else:
                contador.mostrar_resultados()
        
        elif opcion == "5":
            # Texto de ejemplo sobre estructuras de datos
            texto_ejemplo = """
            Las tablas hash son estructuras de datos fundamentales en la programación.
            Una tabla hash permite almacenar datos de forma eficiente utilizando
            una función hash. La función hash convierte una clave en un índice de
            la tabla. Las tablas hash son muy rápidas para búsquedas, inserciones
            y eliminaciones. El tiempo promedio de estas operaciones es O(1).
            
            Existen diferentes implementaciones de tablas hash como HashMap,
            HashSet, LinkedHashMap y TreeMap. Cada implementación tiene sus
            características específicas. El HashMap no mantiene orden, mientras
            que LinkedHashMap mantiene el orden de inserción. El TreeMap mantiene
            las claves ordenadas. El HashSet se utiliza para almacenar elementos
            únicos sin duplicados.
            
            Las colisiones en tablas hash ocurren cuando dos claves diferentes
            producen el mismo índice. Para resolver colisiones existen métodos
            como encadenamiento y direccionamiento abierto. El encadenamiento
            utiliza listas enlazadas para manejar colisiones. El direccionamiento
            abierto busca otra posición disponible en la tabla.
            """
            
            contador = ContadorPalabras()  # Reiniciar contador
            total = contador.procesar_texto(texto_ejemplo)
            print(f"\n✓ Texto de ejemplo procesado.")
            print(f"✓ Total de palabras analizadas: {total}")
            contador.mostrar_resultados()
        
        elif opcion == "6":
            print("\n¡Gracias por usar el Contador de Frecuencia de Palabras!")
            print("Desarrollado como ejemplo de HashMap - Universidad Don Bosco\n")
            break
        
        else:
            print("\n✗ Opción inválida. Por favor seleccione 1-6.")


def demostrar_complejidad():
    """
    Función para demostrar la complejidad O(1) del HashMap
    """
    print("\n" + "="*60)
    print("DEMOSTRACIÓN DE COMPLEJIDAD TEMPORAL")
    print("="*60)
    
    import time
    
    contador = ContadorPalabras()
    
    # Crear un texto grande
    texto = " ".join(["palabra" + str(i % 1000) for i in range(100000)])
    
    print("\nProcesando 100,000 palabras...")
    inicio = time.time()
    contador.procesar_texto(texto)
    fin = time.time()
    
    print(f"✓ Tiempo de procesamiento: {(fin - inicio):.4f} segundos")
    print(f"✓ Palabras únicas encontradas: {len(contador.frecuencias)}")
    
    # Demostrar búsqueda O(1)
    print("\nRealizando 1,000 búsquedas...")
    inicio = time.time()
    for i in range(1000):
        contador.buscar_palabra("palabra" + str(i % 100))
    fin = time.time()
    
    print(f"✓ Tiempo de 1,000 búsquedas: {(fin - inicio):.4f} segundos")
    print(f"✓ Tiempo promedio por búsqueda: {(fin - inicio) / 1000:.6f} segundos")
    print("\n💡 Nota: El tiempo de búsqueda es constante O(1), independiente")
    print("   del tamaño de la tabla hash.")
    print("="*60)


if __name__ == "__main__":
    print("""
    ╔════════════════════════════════════════════════════════════╗
    ║  CONTADOR DE FRECUENCIA DE PALABRAS CON HASH TABLE        ║
    ║  Universidad Don Bosco                                     ║
    ║  Programación con Estructuras de Datos                     ║
    ╚════════════════════════════════════════════════════════════╝
    """)
    
    # Descomentar para ver demostración de complejidad
    # demostrar_complejidad()
    
    menu_principal()
