
def calcular_descuento(precio, porcentaje=10):
    """Función básica para calcular descuentos con un porcentaje establecido por defecto"""
    if precio <= 0:
        raise ValueError("El precio debe ser positivo")
    if porcentaje < 0 or porcentaje > 100:
        raise ValueError("El porcentaje debe estar entre 0 y 100")

    descuento = precio * (porcentaje / 100)
    return precio - descuento


def aplicar_cupon(precio, codigo_cupon):
    """Aplica descuentos según códigos de cupón válidos"""
    cupones_validos = {
        "BIENVENIDA": 15,
        "VERANO2024": 20,
        "CLIENTE_VIP": 25,
        "PRIMERACOMPRA": 10
    }

    if precio <= 0:
        raise ValueError("El precio debe ser positivo")

    if codigo_cupon not in cupones_validos:
        raise ValueError("Cupón no válido")

    porcentaje = cupones_validos[codigo_cupon]
    descuento = precio * (porcentaje / 100)
    return precio - descuento


def comprar_con_cupon(precio, porcentaje, codigo_cupon):
    """Aplica descuento base + cupón adicional """
    precio_con_descuento = calcular_descuento(precio, porcentaje)
    precio_final = aplicar_cupon(precio_con_descuento, codigo_cupon)
    return precio_final