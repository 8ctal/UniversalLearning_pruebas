"""
Gestión de Biblioteca - Ejercicio 1.2
Sistema simple para gestionar una biblioteca utilizando POO.
"""

from datetime import datetime, timedelta
from typing import List, Optional, Dict


class Libro:
    """
    Clase que representa un libro en la biblioteca.
    """
    
    def __init__(self, titulo: str, autor: str, isbn: str) -> None:
        """
        Inicializa un libro.
        
        Args:
            titulo: Título del libro
            autor: Autor del libro
            isbn: ISBN único del libro
        """
        if not titulo or not titulo.strip():
            raise ValueError("El título no puede estar vacío")
        if not autor or not autor.strip():
            raise ValueError("El autor no puede estar vacío")
        if not isbn or not isbn.strip():
            raise ValueError("El ISBN no puede estar vacío")
        
        self.titulo: str = titulo.strip()
        self.autor: str = autor.strip()
        self.isbn: str = isbn.strip()
        self.disponible: bool = True
        self.fecha_prestamo: Optional[datetime] = None
        self.usuario_actual: Optional[str] = None
    
    def prestar(self, id_usuario: str, fecha_prestamo: datetime) -> None:
        """
        Marca el libro como prestado.
        
        Args:
            id_usuario: ID del usuario que toma el libro
            fecha_prestamo: Fecha del préstamo
            
        Raises:
            ValueError: Si el libro no está disponible
        """
        if not self.disponible:
            raise ValueError(f"El libro '{self.titulo}' no está disponible")
        
        self.disponible = False
        self.fecha_prestamo = fecha_prestamo
        self.usuario_actual = id_usuario
    
    def devolver(self) -> None:
        """
        Marca el libro como devuelto.
        
        Raises:
            ValueError: Si el libro ya está disponible
        """
        if self.disponible:
            raise ValueError(f"El libro '{self.titulo}' ya está disponible")
        
        self.disponible = True
        self.fecha_prestamo = None
        self.usuario_actual = None
    
    def __str__(self) -> str:
        """Representación en string del libro."""
        estado = "Disponible" if self.disponible else f"Prestado a {self.usuario_actual}"
        return f"Libro(título='{self.titulo}', autor='{self.autor}', ISBN='{self.isbn}', {estado})"


class Usuario:
    """
    Clase que representa un usuario de la biblioteca.
    """
    
    def __init__(self, nombre: str, id_usuario: str) -> None:
        """
        Inicializa un usuario.
        
        Args:
            nombre: Nombre del usuario
            id_usuario: ID único del usuario
        """
        if not nombre or not nombre.strip():
            raise ValueError("El nombre no puede estar vacío")
        if not id_usuario or not id_usuario.strip():
            raise ValueError("El ID de usuario no puede estar vacío")
        
        self.nombre: str = nombre.strip()
        self.id_usuario: str = id_usuario.strip()
        self.libros_prestados: List[str] = []  # Lista de ISBNs
    
    def agregar_prestamo(self, isbn: str) -> None:
        """
        Agrega un libro a la lista de préstamos del usuario.
        
        Args:
            isbn: ISBN del libro prestado
        """
        if isbn not in self.libros_prestados:
            self.libros_prestados.append(isbn)
    
    def remover_prestamo(self, isbn: str) -> None:
        """
        Remueve un libro de la lista de préstamos del usuario.
        
        Args:
            isbn: ISBN del libro devuelto
        """
        if isbn in self.libros_prestados:
            self.libros_prestados.remove(isbn)
    
    def __str__(self) -> str:
        """Representación en string del usuario."""
        return f"Usuario(nombre='{self.nombre}', id='{self.id_usuario}', libros={len(self.libros_prestados)})"


class Biblioteca:
    """
    Clase que gestiona la biblioteca, libros y usuarios.
    """
    
    def __init__(self, dias_prestamo: int, multa_por_dia: float) -> None:
        """
        Inicializa la biblioteca.
        
        Args:
            dias_prestamo: Período de préstamo en días
            multa_por_dia: Multa por día de retraso en unidades monetarias
        """
        if dias_prestamo <= 0:
            raise ValueError("Los días de préstamo deben ser mayores a 0")
        if multa_por_dia < 0:
            raise ValueError("La multa por día no puede ser negativa")
        
        self.libros: Dict[str, Libro] = {}  # Dict[ISBN, Libro]
        self.usuarios: Dict[str, Usuario] = {}  # Dict[ID, Usuario]
        self.dias_prestamo: int = dias_prestamo
        self.multa_por_dia: float = multa_por_dia
    
    def agregar_libro(self, libro: Libro) -> None:
        """
        Agrega un libro a la biblioteca.
        
        Args:
            libro: Instancia de Libro a agregar
            
        Raises:
            ValueError: Si el ISBN ya existe
        """
        if libro.isbn in self.libros:
            raise ValueError(f"El libro con ISBN '{libro.isbn}' ya existe en la biblioteca")
        
        self.libros[libro.isbn] = libro
    
    def registrar_usuario(self, usuario: Usuario) -> None:
        """
        Registra un usuario en la biblioteca.
        
        Args:
            usuario: Instancia de Usuario a registrar
            
        Raises:
            ValueError: Si el ID de usuario ya existe
        """
        if usuario.id_usuario in self.usuarios:
            raise ValueError(f"El usuario con ID '{usuario.id_usuario}' ya está registrado")
        
        self.usuarios[usuario.id_usuario] = usuario
    
    def prestar_libro(self, isbn: str, id_usuario: str, fecha_prestamo: Optional[datetime] = None) -> None:
        """
        Presta un libro a un usuario.
        
        Args:
            isbn: ISBN del libro a prestar
            id_usuario: ID del usuario que solicita el préstamo
            fecha_prestamo: Fecha del préstamo (por defecto usa la fecha actual)
            
        Raises:
            ValueError: Si el libro o usuario no existen, o si el libro no está disponible
        """
        if isbn not in self.libros:
            raise ValueError(f"El libro con ISBN '{isbn}' no existe en la biblioteca")
        
        if id_usuario not in self.usuarios:
            raise ValueError(f"El usuario con ID '{id_usuario}' no está registrado")
        
        if fecha_prestamo is None:
            fecha_prestamo = datetime.now()
        
        libro = self.libros[isbn]
        libro.prestar(id_usuario, fecha_prestamo)
        self.usuarios[id_usuario].agregar_prestamo(isbn)
    
    def devolver_libro(self, isbn: str) -> float:
        """
        Devuelve un libro a la biblioteca y calcula multa si aplica.
        
        Args:
            isbn: ISBN del libro a devolver
            
        Returns:
            Monto de multa a pagar (0 si no hay retraso)
            
        Raises:
            ValueError: Si el libro no existe o ya está disponible
        """
        if isbn not in self.libros:
            raise ValueError(f"El libro con ISBN '{isbn}' no existe en la biblioteca")
        
        libro = self.libros[isbn]
        
        if libro.usuario_actual:
            self.usuarios[libro.usuario_actual].remover_prestamo(isbn)
        
        multa = self.calcular_multa(libro)
        libro.devolver()
        
        return multa
    
    def buscar_libro(self, termino: str) -> List[Libro]:
        """
        Busca libros por título o autor.
        
        Args:
            termino: Término de búsqueda (título o autor)
            
        Returns:
            Lista de libros que coinciden con el término
        """
        if not termino or not termino.strip():
            return []
        
        termino_lower = termino.lower().strip()
        resultados: List[Libro] = []
        
        for libro in self.libros.values():
            if (termino_lower in libro.titulo.lower() or 
                termino_lower in libro.autor.lower()):
                resultados.append(libro)
        
        return resultados
    
    def calcular_multa(self, libro: Libro) -> float:
        """
        Calcula la multa por retraso en la devolución de un libro.
        
        Args:
            libro: Libro para calcular la multa
            
        Returns:
            Monto de multa a pagar (0 si no hay retraso)
        """
        if libro.disponible or libro.fecha_prestamo is None:
            return 0.0
        
        fecha_vencimiento = libro.fecha_prestamo + timedelta(days=self.dias_prestamo)
        fecha_actual = datetime.now()
        
        if fecha_actual <= fecha_vencimiento:
            return 0.0
        
        dias_retraso = (fecha_actual - fecha_vencimiento).days
        return dias_retraso * self.multa_por_dia
    
    def obtener_libros_disponibles(self) -> List[Libro]:
        """
        Obtiene todos los libros disponibles.
        
        Returns:
            Lista de libros disponibles
        """
        return [libro for libro in self.libros.values() if libro.disponible]
    
    def obtener_libros_prestados(self) -> List[Libro]:
        """
        Obtiene todos los libros prestados.
        
        Returns:
            Lista de libros prestados
        """
        return [libro for libro in self.libros.values() if not libro.disponible]


def main() -> None:
    """
    Función principal que demuestra el funcionamiento del sistema.
    """
    # Crear biblioteca
    biblioteca = Biblioteca(dias_prestamo=14, multa_por_dia=1.0)
    
    # Agregar libros
    libro1 = Libro("El Quijote", "Miguel de Cervantes", "978-84-376-0494-7")
    libro2 = Libro("Cien años de soledad", "Gabriel García Márquez", "978-84-376-0495-8")
    libro3 = Libro("1984", "George Orwell", "978-84-376-0496-9")
    libro4 = Libro("Don Quijote de la Mancha", "Miguel de Cervantes", "978-84-376-0497-0")
    
    biblioteca.agregar_libro(libro1)
    biblioteca.agregar_libro(libro2)
    biblioteca.agregar_libro(libro3)
    biblioteca.agregar_libro(libro4)
    
    print("Libros agregados a la biblioteca:")
    for libro in biblioteca.libros.values():
        print(f"  - {libro}")
    print()
    
    # Registrar usuarios
    usuario1 = Usuario("Juan Pérez", "USR001")
    usuario2 = Usuario("María García", "USR002")
    
    biblioteca.registrar_usuario(usuario1)
    biblioteca.registrar_usuario(usuario2)
    
    print("Usuarios registrados:")
    for usuario in biblioteca.usuarios.values():
        print(f"  - {usuario}")
    print()
    
    # Demostrar funcionalidades
    print("=" * 60)
    print("DEMOSTRACIÓN DE FUNCIONALIDADES")
    print("=" * 60)
    print()
    
    # Préstamo de libros
    print("1. Préstamo de libros:")
    biblioteca.prestar_libro("978-84-376-0494-7", "USR001")
    biblioteca.prestar_libro("978-84-376-0495-8", "USR002")
    print(f"   Libro prestado: {biblioteca.libros['978-84-376-0494-7']}")
    print(f"   Libro prestado: {biblioteca.libros['978-84-376-0495-8']}")
    print()
    
    # Búsqueda de libros
    print("2. Búsqueda de libros:")
    resultados = biblioteca.buscar_libro("Cervantes")
    print(f"   Búsqueda por 'Cervantes': {len(resultados)} resultados")
    for libro in resultados:
        print(f"     - {libro.titulo} ({libro.autor})")
    print()
    
    resultados2 = biblioteca.buscar_libro("soledad")
    print(f"   Búsqueda por 'soledad': {len(resultados2)} resultados")
    for libro in resultados2:
        print(f"     - {libro.titulo} ({libro.autor})")
    print()
    
    # Libros disponibles
    print("3. Libros disponibles:")
    disponibles = biblioteca.obtener_libros_disponibles()
    print(f"   Total disponibles: {len(disponibles)}")
    for libro in disponibles:
        print(f"     - {libro.titulo}")
    print()
    
    # Libros prestados
    print("4. Libros prestados:")
    prestados = biblioteca.obtener_libros_prestados()
    print(f"   Total prestados: {len(prestados)}")
    for libro in prestados:
        print(f"     - {libro.titulo} (Usuario: {libro.usuario_actual})")
    print()
    
    # Devolución de libro
    print("5. Devolución de libro:")
    multa = biblioteca.devolver_libro("978-84-376-0494-7")
    print(f"   Libro devuelto: {biblioteca.libros['978-84-376-0494-7']}")
    print(f"   Multa calculada: ${multa:.2f}")
    print()
    
    # Simular retraso (prestar con fecha pasada)
    print("6. Simulación de retraso:")
    fecha_pasada = datetime.now() - timedelta(days=20)  # 20 días atrás
    biblioteca.prestar_libro("978-84-376-0496-9", "USR001", fecha_pasada)
    libro_retrasado = biblioteca.libros["978-84-376-0496-9"]
    multa_retraso = biblioteca.calcular_multa(libro_retrasado)
    print(f"   Libro con retraso: {libro_retrasado.titulo}")
    print(f"   Días de préstamo: {biblioteca.dias_prestamo}")
    print(f"   Días transcurridos: 20")
    print(f"   Multa por retraso: ${multa_retraso:.2f}")
    print()
    
    print("=" * 60)


if __name__ == "__main__":
    main()

