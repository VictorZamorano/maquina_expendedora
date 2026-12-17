"""Interfaz de consola construida con rich: tablas y entradas validadas."""

from rich.console import Console
from rich.prompt import Confirm, IntPrompt, Prompt
from rich.table import Table

consola = Console()


def mensaje(texto, estilo=""):
    consola.print(f"[{estilo}]{texto}[/{estilo}]" if estilo else texto)


def error(texto):
    mensaje(texto, "red")


def pedir_nombre():
    return Prompt.ask("Nombre del cliente").strip()


def mostrar_catalogo(productos):
    tabla = Table(title="Catálogo de productos")
    tabla.add_column("ID", justify="center", style="cyan", no_wrap=True)
    tabla.add_column("Nombre del producto", style="magenta")
    tabla.add_column("Precio", justify="right", style="green")
    tabla.add_column("Cantidad disponible", justify="center", style="yellow")
    for producto_id, nombre, precio, cantidad in productos:
        tabla.add_row(str(producto_id), nombre, f"${precio:,}".replace(",", "."), str(cantidad))
    consola.print(tabla)
    consola.print(
        "[dim]Escriba 0 para terminar su selección y pagar "
        "(o salir si aún no eligió productos).[/dim]"
    )


def pedir_id(productos):
    ids = {producto[0] for producto in productos}
    while True:
        producto_id = IntPrompt.ask("Seleccione el ID del producto")
        if producto_id == 0 or producto_id in ids:
            return producto_id
        error("Ese producto no existe. Seleccione un ID del catálogo.")


def pedir_cantidad(disponible):
    while True:
        cantidad = IntPrompt.ask("Cantidad a comprar", default=1)
        if 1 <= cantidad <= disponible:
            return cantidad
        error(
            f"Solo hay {disponible} unidades disponibles. "
            f"Ingrese una cantidad entre 1 y {disponible}."
        )


def seguir_comprando():
    # Confirm.ask usa y/n por defecto; lo adaptamos a s/n para el prompt en español.
    return Confirm.ask("¿Desea seguir comprando?", choices=["s", "n"], default=True)


def pedir_forma_pago():
    consola.print("[dim]1 = Débito · 2 = Crédito [/dim]")
    opcion = Prompt.ask(
        "Forma de pago", choices=["1", "2"], case_sensitive=False
    ).lower()
    return {"1": "débito", "2": "crédito"}[opcion]

# Muestra un resumen de la compra, incluyendo el descuento si corresponde.
def mostrar_resumen(nombre, detalles, cantidad_productos, monto, descuento, total_pagar, forma_pago):
    tabla = Table(title="Resumen de compra")
    tabla.add_column("Producto", style="magenta")
    tabla.add_column("Cantidad", justify="center", style="yellow")
    tabla.add_column("Valor acumulado", justify="right", style="green")
    for nombre_producto, cantidad, subtotal in detalles:
        tabla.add_row(nombre_producto, str(cantidad), f"${subtotal:,}".replace(",", "."))
    consola.print(tabla)
    consola.print(f"Nombre del cliente: [bold]{nombre}[/bold]")
    consola.print(f"Forma de pago: {forma_pago}")
    consola.print(f"Cantidad de productos comprados: {cantidad_productos}")
    consola.print(f"Monto final: ${monto:,}".replace(",", "."))
    if descuento:
        consola.print(f"Descuento por crédito (3%): -${descuento:,}".replace(",", "."))
        consola.print(f"Monto final con descuento: [bold green]${total_pagar:,}".replace(",", "."))