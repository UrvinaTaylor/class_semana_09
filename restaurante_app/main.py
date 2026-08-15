import sys
from typing import Dict, Callable, Tuple
from modelos.producto import Producto
from modelos.usuario import Usuario
from servicios.restaurante import Restaurante


# TUPLA (tuple): Estructura inmutable para datos estables como las opciones del menú
OPCIONES_MENU: Tuple[str, ...] = (
    "1. Registrar producto",
    "2. Buscar producto",
    "3. Actualizar producto",
    "4. Eliminar producto",
    "5. Listar productos",
    "6. Registrar usuario",
    "7. Listar usuarios",
    "8. Mostrar categorías únicas",
    "9. Salir"
)


def mostrar_encabezado() -> None:
    print("\n" + "=" * 40)
    print("        SISTEMA DE RESTAURANTE        ")
    print("=" * 40)
    for opcion in OPCIONES_MENU:
        if opcion.startswith("6.") or opcion.startswith("8."):
            print("-" * 40)
        print(opcion)
    print("=" * 40)


# FUNCIONES DE INTERACCIÓN POR CONSOLA

def ejecutar_registro_producto(servicio: Restaurante) -> None:
    print("\n--- Registrar Producto ---")
    codigo = input("Código del producto: ").strip()
    if not codigo:
        print("Error: El código no puede estar vacío.")
        return
    nombre = input("Nombre del producto: ").strip()
    categoria = input("Categoría (ej. Bebidas, Platos, Postres): ").strip()
    
    try:
        precio = float(input("Precio: $"))
        if precio <= 0:
            print("Error: El precio debe ser un número positivo.")
            return
    except ValueError:
        print("Error: Ingrese un precio numérico válido.")
        return

    nuevo_p = Producto(codigo, nombre, categoria, precio)
    if servicio.registrar_producto(nuevo_p):
        print("¡Producto registrado con éxito!")
    else:
        print("Error: Ya existe un producto con ese código.")


def ejecutar_busqueda_producto(servicio: Restaurante) -> None:
    print("\n--- Buscar Producto ---")
    codigo = input("Ingrese el código a buscar: ").strip()
    prod = servicio.buscar_producto_por_codigo(codigo)
    if prod:
        print(f"Encontrado -> {prod}")
    else:
        print("No se encontró ningún producto con ese código.")


def ejecutar_actualizacion_producto(servicio: Restaurante) -> None:
    print("\n--- Actualizar Producto ---")
    codigo = input("Código del producto a actualizar: ").strip()
    prod = servicio.buscar_producto_por_codigo(codigo)
    if not prod:
        print("Error: El producto no existe.")
        return

    print(f"Datos actuales: {prod}")
    nuevo_nombre = input("Nuevo nombre: ").strip()
    nueva_categoria = input("Nueva categoría: ").strip()
    try:
        nuevo_precio = float(input("Nuevo precio: $"))
        if nuevo_precio <= 0:
            print("Error: El precio debe ser mayor a 0.")
            return
    except ValueError:
        print("Error: Entrada de precio inválida.")
        return

    if servicio.actualizar_producto(codigo, nuevo_nombre, nueva_categoria, nuevo_precio):
        print("¡Producto actualizado exitosamente!")


def ejecutar_eliminacion_producto(servicio: Restaurante) -> None:
    print("\n--- Eliminar Producto ---")
    codigo = input("Código del producto a eliminar: ").strip()
    if servicio.eliminar_producto(codigo):
        print("¡Producto eliminado del sistema!")
    else:
        print("Error: No se encontró un producto con ese código.")


def ejecutar_listado_productos(servicio: Restaurante) -> None:
    print("\n--- Lista de Productos ---")
    productos = servicio.obtener_productos()
    if not productos:
        print("No hay productos registrados en el sistema.")
    else:
        for p in productos:
            print(p)


def ejecutar_registro_usuario(servicio: Restaurante) -> None:
    print("\n--- Registrar Usuario ---")
    identificacion = input("Identificación / Cédula: ").strip()
    if not identificacion:
        print("Error: La identificación no puede estar vacía.")
        return
    nombre = input("Nombre completo: ").strip()
    correo = input("Correo electrónico: ").strip()

    nuevo_u = Usuario(identificacion, nombre, correo)
    if servicio.registrar_usuario(nuevo_u):
        print("¡Usuario registrado con éxito!")
    else:
        print("Error: Ya existe un usuario con esa identificación.")


def ejecutar_listado_usuarios(servicio: Restaurante) -> None:
    print("\n--- Lista de Usuarios ---")
    usuarios = servicio.obtener_usuarios()
    if not usuarios:
        print("No hay usuarios registrados en el sistema.")
    else:
        for u in usuarios:
            print(u)


def ejecutar_mostrar_categorias(servicio: Restaurante) -> None:
    print("\n--- Categorías Únicas Registradas ---")
    categorias = servicio.obtener_categorias_unicas()
    if not categorias:
        print("No existen categorías disponibles todavia.")
    else:
        for cat in categorias:
            print(f"• {cat}")


def ejecutar_salida(servicio: Restaurante) -> None:
    print("\n¡Gracias por utilizar el Sistema de Restaurante! Hasta luego.")
    sys.exit()


def main() -> None:
    servicio_restaurante = Restaurante()

    # DICCIONARIO (dict): Mapeo funcional de clave (opción) -> valor (función a ejecutar)
    despachador_menu: Dict[str, Callable[[Restaurante], None]] = {
        "1": ejecutar_registro_producto,
        "2": ejecutar_busqueda_producto,
        "3": ejecutar_actualizacion_producto,
        "4": ejecutar_eliminacion_producto,
        "5": ejecutar_listado_productos,
        "6": ejecutar_registro_usuario,
        "7": ejecutar_listado_usuarios,
        "8": ejecutar_mostrar_categorias,
        "9": ejecutar_salida
    }

    while True:
        mostrar_encabezado()
        opcion = input("Seleccione una opción (1-9): ").strip()
        
        accion = despachador_menu.get(opcion)
        if accion:
            accion(servicio_restaurante)
        else:
            print("\nError: Opción no válida. Intente de nuevo.")


if __name__ == "__main__":
    main()