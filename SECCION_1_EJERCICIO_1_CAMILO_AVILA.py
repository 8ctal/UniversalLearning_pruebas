"""
Análisis de Texto - Ejercicio 1.1
Programa que analiza un texto y extrae información estadística.
"""

import sys
from collections import Counter
from typing import List, Tuple


def contar_palabras(texto: str) -> int:
    """
    Cuenta el número total de palabras en el texto.
    
    Args:
        texto: Cadena de texto a analizar
        
    Returns:
        Número total de palabras encontradas
        
    Raises:
        ValueError: Si el texto está vacío o es None
    """
    if not texto or not texto.strip():
        raise ValueError("El texto no puede estar vacío")
    
    palabras = texto.split()
    return len(palabras)


def palabras_frecuentes(texto: str, n: int) -> List[Tuple[str, int]]:
    """
    Identifica las n palabras más frecuentes en el texto.
    
    Args:
        texto: Cadena de texto a analizar
        n: Número de palabras más frecuentes a retornar
        
    Returns:
        Lista de tuplas (palabra, frecuencia) ordenadas por frecuencia descendente
        
    Raises:
        ValueError: Si el texto está vacío, n es menor o igual a 0
    """
    if not texto or not texto.strip():
        raise ValueError("El texto no puede estar vacío")
    
    if n <= 0:
        raise ValueError("El número n debe ser mayor a 0")
    
    # Normalizar: convertir a minúsculas y eliminar puntuación básica
    palabras = texto.lower().split()
    palabras_limpias = [palabra.strip('.,!?;:()[]{}"\'') for palabra in palabras]
    palabras_limpias = [p for p in palabras_limpias if p]  # Eliminar strings vacíos
    
    if not palabras_limpias:
        return []
    
    contador = Counter(palabras_limpias)
    return contador.most_common(n)


def longitud_promedio(texto: str) -> float:
    """
    Calcula la longitud promedio de las palabras en el texto.
    
    Args:
        texto: Cadena de texto a analizar
        
    Returns:
        Longitud promedio de las palabras
        
    Raises:
        ValueError: Si el texto está vacío o no contiene palabras
    """
    if not texto or not texto.strip():
        raise ValueError("El texto no puede estar vacío")
    
    palabras = texto.split()
    if not palabras:
        raise ValueError("El texto no contiene palabras")
    
    total_caracteres = sum(len(palabra.strip('.,!?;:()[]{}"\'')) for palabra in palabras)
    return total_caracteres / len(palabras)


def contar_oraciones(texto: str) -> int:
    """
    Cuenta el número de oraciones en el texto (separadas por puntos).
    
    Args:
        texto: Cadena de texto a analizar
        
    Returns:
        Número de oraciones encontradas
        
    Raises:
        ValueError: Si el texto está vacío
    """
    if not texto or not texto.strip():
        raise ValueError("El texto no puede estar vacío")
    
    # Contar puntos que no sean parte de abreviaciones comunes
    # Separar por puntos y filtrar strings vacíos
    oraciones = [o.strip() for o in texto.split('.') if o.strip()]
    
    # Si el texto termina con punto, puede haber un string vacío al final
    # pero ya lo filtramos, así que contamos las oraciones encontradas
    return len(oraciones) if oraciones else 1 if texto.strip() else 0


def es_palindromo(palabra: str) -> bool:
    """
    Verifica si una palabra es un palíndromo.
    
    Args:
        palabra: Palabra a verificar
        
    Returns:
        True si es palíndromo, False en caso contrario
    """
    palabra_limpia = palabra.lower().strip('.,!?;:()[]{}"\'')
    if not palabra_limpia:
        return False
    
    return palabra_limpia == palabra_limpia[::-1]


def detectar_palindromos(texto: str) -> List[str]:
    """
    Detecta palabras palíndromas en el texto.
    
    Args:
        texto: Cadena de texto a analizar
        
    Returns:
        Lista de palabras palíndromas encontradas (sin duplicados)
        
    Raises:
        ValueError: Si el texto está vacío
    """
    if not texto or not texto.strip():
        raise ValueError("El texto no puede estar vacío")
    
    palabras = texto.split()
    palindromos = []
    palindromos_vistos = set()
    
    for palabra in palabras:
        palabra_limpia = palabra.lower().strip('.,!?;:()[]{}"\'')
        if palabra_limpia and es_palindromo(palabra_limpia):
            if palabra_limpia not in palindromos_vistos:
                palindromos.append(palabra_limpia)
                palindromos_vistos.add(palabra_limpia)
    
    return palindromos


def leer_texto(archivo: str = None) -> str:
    """
    Lee texto desde un archivo o desde la entrada estándar.
    
    Args:
        archivo: Ruta al archivo de texto. Si es None, lee desde stdin.
        
    Returns:
        Contenido del texto leído
        
    Raises:
        FileNotFoundError: Si el archivo no existe
        IOError: Si hay un error al leer el archivo
    """
    if archivo:
        try:
            with open(archivo, 'r', encoding='utf-8') as f:
                return f.read()
        except FileNotFoundError:
            raise FileNotFoundError(f"El archivo '{archivo}' no fue encontrado")
        except IOError as e:
            raise IOError(f"Error al leer el archivo: {e}")
    else:
        print("Ingrese el texto (presione Ctrl+D o Ctrl+Z para finalizar):")
        try:
            return sys.stdin.read()
        except KeyboardInterrupt:
            raise ValueError("Entrada cancelada por el usuario")


def imprimir_resultados(texto: str) -> None:
    """
    Imprime los resultados del análisis de texto.
    
    Args:
        texto: Texto a analizar
    """
    print("=" * 60)
    print("ANÁLISIS DE TEXTO")
    print("=" * 60)
    print()
    
    try:
        total_palabras = contar_palabras(texto)
        print(f"Total de palabras: {total_palabras}")
    except ValueError as e:
        print(f"Error al contar palabras: {e}")
        return
    
    print()
    print("Palabras más frecuentes:")
    try:
        frecuentes = palabras_frecuentes(texto, 5)
        for palabra, frecuencia in frecuentes:
            print(f"  - '{palabra}': {frecuencia} veces")
    except ValueError as e:
        print(f"Error al encontrar palabras frecuentes: {e}")
    
    print()
    try:
        promedio = longitud_promedio(texto)
        print(f"Longitud promedio de palabras: {promedio:.2f} caracteres")
    except ValueError as e:
        print(f"Error al calcular longitud promedio: {e}")
    
    print()
    try:
        num_oraciones = contar_oraciones(texto)
        print(f"Número de oraciones: {num_oraciones}")
    except ValueError as e:
        print(f"Error al contar oraciones: {e}")
    
    print()
    print("Palíndromos encontrados:")
    try:
        palindromos = detectar_palindromos(texto)
        if palindromos:
            for palindromo in palindromos:
                print(f"  - '{palindromo}'")
        else:
            print("  No se encontraron palíndromos")
    except ValueError as e:
        print(f"Error al detectar palíndromos: {e}")
    
    print()
    print("=" * 60)


def main() -> None:
    """
    Función principal del programa.
    """
    if len(sys.argv) > 1:
        # Leer desde archivo
        archivo = sys.argv[1]
        try:
            texto = leer_texto(archivo)
        except (FileNotFoundError, IOError) as e:
            print(f"Error: {e}")
            sys.exit(1)
    else:
        # Leer desde consola
        try:
            texto = leer_texto()
        except ValueError as e:
            print(f"Error: {e}")
            sys.exit(1)
    
    if not texto or not texto.strip():
        print("Error: No se proporcionó texto para analizar")
        sys.exit(1)
    
    imprimir_resultados(texto)


if __name__ == "__main__":
    main()

