"""
Tests de INTEGRACIÓN - Prueban que múltiples funciones trabajen JUNTAS correctamente
"""
import pytest
from descuentos import comprar_con_cupon


class TestIntegracionCompraConCupon:
    """Tests de integración para el flujo completo de compra"""

    def test_flujo_completo_bienvenida(self):
        """
        Flujo: Producto con descuento + cupón bienvenida
        """
        resultado = comprar_con_cupon(100, 10, "BIENVENIDA")
        assert resultado == 76.5

    def test_flujo_completo_verano(self):
        """
        Flujo: Producto con descuento + cupón verano
        """
        resultado = comprar_con_cupon(200, 20, "VERANO2024")
        assert resultado == 128

    def test_flujo_sin_descuento_base(self):
        """
        Flujo: Sin descuento, solo cupón
        """
        resultado = comprar_con_cupon(100, 0, "CLIENTE_VIP")
        assert resultado == 75

    def test_flujo_descuento_maximo(self):

        resultado = comprar_con_cupon(1000, 50, "CLIENTE_VIP")
        assert resultado == 375

    def test_error_cupon_invalido_en_flujo(self):
        """El flujo completo debe fallar si el cupón es inválido"""

        with pytest.raises(ValueError, match="Cupón no válido"):
            comprar_con_cupon(100, 10, "CUPON_FAKE")

    def test_error_precio_invalido_en_flujo(self):
        """El flujo completo debe fallar si el precio inicial es inválido"""

        with pytest.raises(ValueError, match="El precio debe ser positivo"):
            comprar_con_cupon(-100, 10, "BIENVENIDA")

    def test_caso_real_tienda_online(self):

        resultado = comprar_con_cupon(50, 15, "PRIMERACOMPRA")
        assert resultado == 38.25


class TestIntegracionCasosEdge:
    """Tests de casos extremos en el flujo de integración"""

    def test_precio_muy_bajo_con_descuentos(self):
        """Producto de 1€ con múltiples descuentos"""
        resultado = comprar_con_cupon(1, 10, "BIENVENIDA")

        assert resultado == pytest.approx(0.765, rel=1e-2)

    def test_precio_alto_descuentos_acumulados(self):
        """Producto caro con descuentos máximos"""
        resultado = comprar_con_cupon(10000, 30, "CLIENTE_VIP")

        assert resultado == 5250