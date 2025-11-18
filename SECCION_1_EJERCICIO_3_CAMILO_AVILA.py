"""
Detección de Ciclos en Grafos Dirigidos - Ejercicio 1.3
Implementa una función que determine si un grafo dirigido contiene un ciclo.
"""

from typing import Dict, List, Set


def tiene_ciclo(grafo: Dict[str, List[str]]) -> bool:
    """
    Determina si un grafo dirigido contiene un ciclo.
    
    Utiliza el algoritmo de búsqueda en profundidad (DFS) con colores:
    - Blanco: nodo no visitado
    - Gris: nodo en proceso (en el stack de recursión)
    - Negro: nodo completamente procesado
    
    Si encontramos un nodo gris durante la búsqueda, significa que hay un ciclo.
    
    Args:
        grafo: Diccionario donde las claves son nodos y los valores son listas
               de nodos adyacentes
        
    Returns:
        True si el grafo contiene un ciclo, False en caso contrario
        
    Raises:
        ValueError: Si el grafo está vacío o tiene estructura inválida
    """
    if not grafo:
        raise ValueError("El grafo no puede estar vacío")
    
    # Verificar que todos los nodos en las listas de adyacencia existan como claves
    for nodo, adyacentes in grafo.items():
        if not isinstance(adyacentes, list):
            raise ValueError(f"Los adyacentes de '{nodo}' deben ser una lista")
        for adyacente in adyacentes:
            if adyacente not in grafo:
                raise ValueError(f"El nodo '{adyacente}' no existe en el grafo")
    
    # Estados: 'blanco' (no visitado), 'gris' (en proceso), 'negro' (procesado)
    estados: Dict[str, str] = {nodo: 'blanco' for nodo in grafo.keys()}
    
    def dfs_visit(nodo: str) -> bool:
        """
        Realiza DFS desde un nodo y detecta ciclos.
        
        Args:
            nodo: Nodo desde el cual iniciar la búsqueda
            
        Returns:
            True si se detecta un ciclo, False en caso contrario
        """
        # Marcar nodo como en proceso (gris)
        estados[nodo] = 'gris'
        
        # Visitar todos los nodos adyacentes
        for adyacente in grafo.get(nodo, []):
            if estados[adyacente] == 'gris':
                # Encontramos un nodo gris: hay un ciclo
                return True
            elif estados[adyacente] == 'blanco':
                # Nodo no visitado: continuar búsqueda
                if dfs_visit(adyacente):
                    return True
        
        # Marcar nodo como completamente procesado (negro)
        estados[nodo] = 'negro'
        return False
    
    # Realizar DFS desde cada nodo no visitado
    for nodo in grafo.keys():
        if estados[nodo] == 'blanco':
            if dfs_visit(nodo):
                return True
    
    return False


def main() -> None:
    """
    Función principal con ejemplos de prueba.
    """
    # Ejemplo 1: Grafo con ciclo
    grafo_con_ciclo = {
        'A': ['B', 'C'],
        'B': ['D'],
        'C': ['D'],
        'D': ['A']  # Este arco crea un ciclo A -> B -> D -> A
    }
    
    # Ejemplo 2: Grafo sin ciclo
    grafo_sin_ciclo = {
        'A': ['B', 'C'],
        'B': ['D'],
        'C': ['D'],
        'D': []
    }
    
    # Ejemplo 3: Grafo con ciclo más complejo
    grafo_ciclo_complejo = {
        'A': ['B'],
        'B': ['C'],
        'C': ['D'],
        'D': ['B']  # Ciclo B -> C -> D -> B
    }
    
    # Ejemplo 4: Grafo con múltiples componentes
    grafo_multiple = {
        'A': ['B'],
        'B': ['C'],
        'C': [],
        'D': ['E'],
        'E': ['D']  # Ciclo D -> E -> D
    }
    
    # Ejemplo 5: Grafo sin arcos
    grafo_vacio_arcos = {
        'A': [],
        'B': [],
        'C': []
    }
    
    print("=" * 60)
    print("DETECCIÓN DE CICLOS EN GRAFOS DIRIGIDOS")
    print("=" * 60)
    print()
    
    print(f"¿El primer grafo tiene ciclo? {tiene_ciclo(grafo_con_ciclo)}")  # Debería imprimir True
    print(f"   Grafo: {grafo_con_ciclo}")
    print()
    
    print(f"¿El segundo grafo tiene ciclo? {tiene_ciclo(grafo_sin_ciclo)}")  # Debería imprimir False
    print(f"   Grafo: {grafo_sin_ciclo}")
    print()
    
    print(f"¿El grafo complejo tiene ciclo? {tiene_ciclo(grafo_ciclo_complejo)}")  # Debería imprimir True
    print(f"   Grafo: {grafo_ciclo_complejo}")
    print()
    
    print(f"¿El grafo múltiple tiene ciclo? {tiene_ciclo(grafo_multiple)}")  # Debería imprimir True
    print(f"   Grafo: {grafo_multiple}")
    print()
    
    print(f"¿El grafo sin arcos tiene ciclo? {tiene_ciclo(grafo_vacio_arcos)}")  # Debería imprimir False
    print(f"   Grafo: {grafo_vacio_arcos}")
    print()
    
    print("=" * 60)


if __name__ == "__main__":
    main()

