"""Máquina expendedora simple: catálogo en variables, sin base de datos ni librerías externas."""
# Autor: Víctor Zamorano Guerra - Universidad mayor - 2026

# Variables globales para el catálogo de productos =======================|
nombres = [
    "Coca-Cola", "Sprite", "Fanta", "Agua mineral", "Jugo de naranja",
    "Té helado", "Café", "Cerveza", "Papas fritas", "Doritos",
    "Chocolate", "Galletas", "Snickers", "Monster", "Redbull",
]
precios = [
    1000, 1000, 1000, 500, 800, 900, 700, 1500, 2000, 2300,
    1300, 2400, 2600, 1500, 1500,
]
cantidades = [10, 8, 6, 12, 7, 5, 9, 6, 4, 5, 8, 10, 3, 4, 6]
DESCUENTO = 0.03  # 3% de descuento para pago a crédito

# ========================================================================|

# Funciones auxiliares ===================================================|
def dinero(valor):
    """Muestra un monto en CLP con punto de miles."""
    return f"${valor:,}".replace(",", ".")

def mostrar_catalogo():
    print("\n" + "=" * 62)
    print("CATÁLOGO DE PRODUCTOS")
    print(f"{'ID':<4} {'Nombre del producto':<20} {'Precio':>10} {'Cantidad disponible':>20}")
    print("-" * 62)
    for i, (nombre, precio, cantidad) in enumerate(zip(nombres, precios, cantidades), 1):
        print(f"{i:<4} {nombre:<20} {dinero(precio):>10} {cantidad:>20}")
    print("=" * 62)
    print("Ingrese 0 para terminar la selección y pagar.\n")


def pedir_entero(mensaje):
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Debe ingresar un número entero. Intente nuevamente.")


def pedir_rango(mensaje, minimo, maximo, error):
    while True:
        valor = pedir_entero(mensaje)
        if minimo <= valor <= maximo:
            return valor
        print(error)


def seguir_comprando():
    while True:
        respuesta = input("¿Desea seguir comprando? (s/n): ").strip().lower()
        if respuesta in ("s", "n"):
            return respuesta == "s"
        print("Opción inválida. Ingrese 's' para sí o 'n' para no.")


def pedir_forma_pago():
    while True:
        print("Formas de pago: 1 = Débito | 2 = Crédito (3% de descuento)")
        opcion = input("Seleccione una forma de pago (1 o 2): ").strip()
        if opcion in ("1", "2"):
            return "débito" if opcion == "1" else "crédito"
        print("Opción inválida. Ingrese 1 o 2.")
# ========================================================================|

# Función para mostrar el resumen de la compra =================================|
def mostrar_resumen(nombre_cliente, detalles, cantidad_productos, total, descuento, total_pagar, forma_pago):
    print("\n" + "=" * 62)
    print("RESUMEN DE COMPRA")
    print("=" * 62)
    print(f"{'Producto':<20} {'Cantidad':>9} {'Valor acumulado':>18}")
    for nombre, cantidad, subtotal in detalles:
        print(f"{nombre:<20} {cantidad:>9} {dinero(subtotal):>18}")
    print("-" * 62)
    print(f"Nombre del cliente: {nombre_cliente}")
    print(f"Forma de pago: {forma_pago}")
    print(f"Cantidad de productos comprados: {cantidad_productos}")
    print(f"Monto final: {dinero(total)}")
    if descuento:
        print(f"Descuento por crédito (3%): -{dinero(descuento)}")
        print(f"Monto final con descuento: {dinero(total_pagar)}")
    print("=" * 62)
# ========================================================================|

# Función principal ======================================================|
def main():
    while True:
        mostrar_catalogo()
        # Validar cliente no vacío
        while True:
            nombre_cliente = input("Nombre del cliente: ").strip()
            if nombre_cliente:
                break
            print("El nombre del cliente no puede estar vacío. Intente nuevamente.")
        carrito = {}

        #  Bucle para seleccionar productos y cantidades
        while True:
            producto = pedir_rango("Seleccione el ID del producto (0 para pagar): ", 0, len(nombres), f"Ese producto no existe. Seleccione un ID entre 1 y {len(nombres)}.")
            if producto == 0:
                break

            disponible = cantidades[producto - 1] - carrito.get(producto, 0)
            if disponible <= 0:
                print(f"Ya no hay unidades disponibles de {nombres[producto - 1]}.")
                continue

            cantidad = pedir_rango("Cantidad a comprar: ", 1, disponible, f"Solo hay {disponible} unidades disponibles. Ingrese una cantidad entre 1 y {disponible}.")
            carrito[producto] = carrito.get(producto, 0) + cantidad

            if not seguir_comprando():
                break

        #  Si no se seleccionaron productos, salir del bucle principal y terminar el programa
        if not carrito:
            print("No se seleccionaron productos. Hasta luego.")
            break

        # Calcular totales y mostrar resumen
        detalles = []
        total = 0
        cantidad_productos = 0
        for producto, cantidad in carrito.items():
            subtotal = precios[producto - 1] * cantidad
            detalles.append((nombres[producto - 1], cantidad, subtotal))
            total += subtotal
            cantidad_productos += cantidad
            cantidades[producto - 1] -= cantidad

        #  Solicitar forma de pago y calcular descuento
        forma_pago = pedir_forma_pago()
        descuento = round(total * DESCUENTO) if forma_pago == "crédito" else 0
        total_pagar = total - descuento

        # Mostrar resumen de la compra
        mostrar_resumen(
            nombre_cliente, detalles, cantidad_productos, total,
            descuento, total_pagar, forma_pago,
        )
        print("\nVolviendo al catálogo con el stock actualizado...\n")


if __name__ == "__main__":
    main()
