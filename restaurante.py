# ============================================
# SISTEMA DE PROMOCIONES - RESTAURANTE COLOMBIANO
# ============================================

menu = [
    ["1/4 de Pollo", "Pollo Asado", 10000],
    ["Medio Pollo", "Pollo Asado", 15000],
    ["Pollo Completo", "Pollo Asado", 30000],
    ["Arroz Chino Libra", "Arroz Chino", 30000],
    ["Arroz Chino Kilo", "Arroz Chino", 50000],
    ["Bandeja Paisa", "Comida Típica", 28000],
    ["Ajiaco", "Sopa", 18000],
    ["Arepa con Queso", "Comida Rápida", 8000]
]

categorias_promocion = ["Pollo Asado", "Arroz Chino"]
umbral = 12000


def calcular_precio_final(categoria, precio_base):
    if categoria in categorias_promocion and precio_base > umbral:
        descuento = precio_base * 0.15
        precio_final = precio_base - descuento
    else:
        precio_final = precio_base

    return precio_final


print("====================================")
print(" RESTAURANTE COLOMBIANO")
print(" PROMOCIONES ESPECIALES")
print("====================================")

for producto in menu:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(categoria, precio_base)

    print("\nProducto:", nombre)
    print("Categoría:", categoria)
    print("Precio Base: $", precio_base)
    print("Precio Final: $", precio_final)

print("\n====================================")
print(" FIN DEL PROGRAMA")
print("====================================")
