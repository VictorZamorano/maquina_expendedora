"""Flujo principal de la máquina expendedora."""

import database
import ui

# Aplica un descuento del 3% si la forma de pago es crédito.
TASA_DESCUENTO = 0.03

def main():
    conn = database.conectar()
    try:
        database.inicializar(conn)
        nombre = ui.pedir_nombre()

        while True:
            productos = database.listar_productos(conn)
            info = {producto[0]: producto for producto in productos}
            ui.mostrar_catalogo(productos)
            carrito = {}

            while True:
                producto_id = ui.pedir_id(productos)
                if producto_id == 0:
                    if not carrito:
                        return
                    break

                _, nombre_producto, precio, stock = info[producto_id]
                disponible = stock - carrito.get(producto_id, 0)
                if disponible <= 0:
                    ui.error(f"Ya apartaste todas las unidades de {nombre_producto}.")
                    continue

                cantidad = ui.pedir_cantidad(disponible)
                carrito[producto_id] = carrito.get(producto_id, 0) + cantidad

                if not ui.seguir_comprando():
                    break

            detalles = []
            total = 0
            cantidad_productos = 0

            # Calcula el total y prepara los detalles de la compra para mostrar en el resumen.
            for producto_id, cantidad in carrito.items():
                _, nombre_producto, precio, _ = info[producto_id]
                subtotal = precio * cantidad
                detalles.append((nombre_producto, cantidad, subtotal))
                total += subtotal
                cantidad_productos += cantidad

            # Pide la forma de pago y calcula el descuento si corresponde.
            forma_pago = ui.pedir_forma_pago()
            descuento = (round(total * TASA_DESCUENTO)) if forma_pago == "crédito" else 0
            total_pagar = total - descuento

            # Descuenta el stock de los productos comprados y muestra el resumen de la compra.
            database.descontar_stock(conn, carrito)
            ui.mostrar_resumen(
                nombre, detalles, cantidad_productos, total, descuento, total_pagar, forma_pago
            )
    finally:
        conn.close()


if __name__ == "__main__":
    main()
