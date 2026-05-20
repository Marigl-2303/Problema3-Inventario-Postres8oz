Python 3.14.3 (v3.14.3:323c59a5e34, Feb  3 2026, 11:41:37) [Clang 16.0.0 (clang-1600.0.26.6)] on darwin
Enter "help" below or click "Help" above for more information.
>>> def calcular_pedido(stock_actual, stock_minimo):
...     if stock_actual < stock_minimo:
...         return stock_minimo - stock_actual
...     else:
...         return 0
... 
... 
... # Stock mínimo ya definido (constante del sistema)
... stock_minimo = {
...     "Oreo": 3,
...     "Maracuyá": 5,
...     "Milo": 4,
...     "Cuatro Leches": 6,
...     "Limón": 5
... }
... 
... inventario = ["Oreo", "Maracuyá", "Milo", "Cuatro Leches", "Limón"]
... 
... print("CONTROL DE INVENTARIO - POSTRES 8 OZ")
... print("-----------------------------------")
... 
... for sabor in inventario:
...     actual = int(input(f"Ingrese stock actual de {sabor}: "))
... 
...     minimo = stock_minimo[sabor]
... 
...     pedido = calcular_pedido(actual, minimo)
... 
...     print("Sabor:", sabor)
...     print("Stock actual:", actual)
...     print("Stock mínimo:", minimo)
...     print("Cantidad a pedir:", pedido)
...     print("-----------------------------------")# -*- coding: latin-1 -*-
