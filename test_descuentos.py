import pytest
from descuentos import calcular_descuento,aplicar_cupon

class TestCalcularDescuento:
    """Tests para la función calcular_descuento"""
    def test_descuento_normal(self):
        assert calcular_descuento(100, 10) == 90
        assert calcular_descuento(200, 25) == 150

    def test_descuento_por_defecto(self):
        assert calcular_descuento(100) == 90  # Prueba que el descuento por defecto es 10%

    def test_precio_cero(self):
        with pytest.raises(ValueError):
            calcular_descuento(0)

    def test_precio_negativo(self):
        with pytest.raises(ValueError):
            calcular_descuento(-50)

    def test_porcentaje_invalido(self):
        with pytest.raises(ValueError):
            calcular_descuento(100, -5)
        with pytest.raises(ValueError):
            calcular_descuento(100, 150)


class TestAplicarCupon:
    """Tests para la función aplicar_cupon"""

    def test_cupon_bienvenida(self):
        """Cupón BIENVENIDA aplica 15% de descuento"""
        resultado = aplicar_cupon(100, "BIENVENIDA")
        assert resultado == 85

    def test_cupon_verano(self):
        """Cupón VERANO2024 aplica 20% de descuento"""
        resultado = aplicar_cupon(100, "VERANO2024")
        assert resultado == 80

    def test_cupon_vip(self):
        """Cupón CLIENTE_VIP aplica 25% de descuento"""
        resultado = aplicar_cupon(100, "CLIENTE_VIP")
        assert resultado == 75

    def test_cupon_invalido(self):
        
        with pytest.raises(ValueError, match="Cupón no válido"):
            aplicar_cupon(100, "CUPON_FALSO")

    def test_precio_negativo_con_cupon(self):

        with pytest.raises(ValueError, match="El precio debe ser positivo"):
            aplicar_cupon(-50, "BIENVENIDA")