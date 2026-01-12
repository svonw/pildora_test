# Mini Proyecto: Descuentos con Tests

Sistema de descuentos con tests unitarios y de integración para aprender TDD.

## Instalación

1. Clona el repo

2. Crea un entorno virtual:
```bash
python -m venv venv
source .venv/bin/activate  # Linux/Mac
.venv\Scripts\activate     # Windows
```

3. Instala las dependencias:
```bash
pip install -r requirements.txt
```

## Ejecutar Tests
```bash
# Todos los tests
pytest -v

# Solo tests unitarios
pytest test_descuentos.py -v

# Solo tests de integración
pytest test_integracion.py -v

#Ejecutar un solo test
pytest test_descuentos.py::TestAplicarCupon -v
```

## Ejercicios: Romper y Arreglar

### 1. Romper test unitario
- **Archivo:** `descuentos.py` línea 9
- **Cambio:** `precio - descuento` → `precio + descuento`
- **Ejecutar:** `pytest test_descuentos.py -v`

### 2. Romper test unitario de cupones
- **Archivo:** `descuentos.py` línea 18  
- **Cambio:** `"BIENVENIDA": 15` → `"BIENVENIDA": 50`
- **Ejecutar:** `pytest test_descuentos.py -v`


## Estructura
```
├── descuentos.py          # Funciones de negocio
├── test_descuentos.py     # Tests unitarios
├── test_integracion.py    # Tests de integración
└── requirements.txt
```
