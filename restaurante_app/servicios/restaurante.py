from typing import List, Optional, Set
from modelos.producto import Producto
from modelos.usuario import Usuario


class Restaurante:
    """Servicio encargado de administrar las colecciones y reglas de negocio del sistema."""

    def __init__(self) -> None:
        # LISTAS (list): Colecciones dinámicas de objetos
        self._productos: List[Producto] = []
        self._usuarios: List[Usuario] = []

    # --- MÉTODOS PARA PRODUCTOS ---

    def registrar_producto(self, producto: Producto) -> bool:
        """Registra un nuevo producto verificando que no exista un código duplicado."""
        if self.buscar_producto_por_codigo(producto.codigo) is not None:
            return False  # Código duplicado
        self._productos.append(producto)
        return True

    def buscar_producto_por_codigo(self, codigo: str) -> Optional[Producto]:
        """Busca y retorna un producto por su código único."""
        for p in self._productos:
            if p.codigo.upper() == codigo.upper():
                return p
        return None

    def actualizar_producto(self, codigo: str, nuevo_nombre: str, nueva_categoria: str, nuevo_precio: float) -> bool:
        """Actualiza los datos de un producto existente."""
        producto = self.buscar_producto_por_codigo(codigo)
        if producto:
            producto.nombre = nuevo_nombre
            producto.categoria = nueva_categoria
            producto.precio = nuevo_precio
            return True
        return False

    def eliminar_producto(self, codigo: str) -> bool:
        """Elimina un producto de la lista según su código."""
        producto = self.buscar_producto_por_codigo(codigo)
        if producto:
            self._productos.remove(producto)
            return True
        return False

    def obtener_productos(self) -> List[Producto]:
        """Devuelve la lista completa de productos."""
        return self._productos

    # --- MÉTODOS PARA USUARIOS ---

    def registrar_usuario(self, usuario: Usuario) -> bool:
        """Registra un nuevo usuario evitando identificaciones duplicadas."""
        for u in self._usuarios:
            if u.identificacion == usuario.identificacion:
                return False  # ID duplicado
        self._usuarios.append(usuario)
        return True

    def obtener_usuarios(self) -> List[Usuario]:
        """Devuelve la lista completa de usuarios."""
        return self._usuarios

    # --- USO DE CONJUNTOS (set) ---

    def obtener_categorias_unicas(self) -> Set[str]:
        """Utiliza un CONJUNTO (set) para extraer y retornar categorías únicas sin duplicados."""
        categorias: Set[str] = {p.categoria.title() for p in self._productos}
        return categorias