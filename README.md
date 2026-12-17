# App de funcionamiento de una maquina expenderora
Aplicación generada para la evaluación final del curso de Programación en Python.

- Autor: Víctor Zamorano.

## Como ejecutar

- Crear el entorno virtual (recomendado):
    py -m venv .venv

- Instalar dependecias:
    .venv\Scripts\python -m pip install -r requirements.txt

- Ejecutar la app:
    .venv\Scripts\python main.py

- En VS Code seleccionar el intérprete de .venv con el comando "Python: Select Interpreter".

## Contenido de los archivos
- database.py - Tabla SQLite, pobla la base de datos con 15 productos y consulta el catálogo.
- ui.py - Tablas y prompts con la dependencia rich; valida id, cantidad, confirmación y forma de pago (1 o d = débito; 2 o c = crédito).
- main.py - Flujo completo: carrito, pago, descuento, resumen y catalogo.
- requirements.txt - Contiene las dependecias
- productos.db - Base de datos