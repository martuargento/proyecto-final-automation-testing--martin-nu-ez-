# Proyecto Final de Automatización de Pruebas

Este repositorio contiene un framework de automatización con pruebas UI (Selenium) y API (Requests), organizado siguiendo Page Object Model y buenas prácticas de pytest.

## Estado frente a la consigna (checklist)

- **Python, pytest, Selenium, Requests**: ✅ Implementado
- **Estructura de carpetas (`page`, `test`, `utils`, `data`, `reporte`)**: ✅ Implementado
- **Page Object Model**: ✅ Implementado (`page/` contiene las clases POM)
- **Al menos 5 casos UI con flujos completos y un negativo**: ✅ Implementado (login, inventario, carrito, checkout, checkout complete; incluye tests negativos de login)
- **Parametrización y datos externos**: ✅ Implementado (`data/`, `utils/example_csv.py`, `utils/faker.py`)
- **Gestión de capturas de pantalla**: ✅ Implementado (capturas al fallar en `reporte/screenshots/` vía `conftest.py`)
- **Pruebas de API (Requests) integradas**: ✅ Implementado (`test/test_reqres.py`)
- **Validación de respuestas en API**: ✅ Implementado en `test/test_reqres.py`
- **Reportes HTML**: ✅ Implementado (`pytest-html` genera `reporte/reporte.html`)
- **Logging**: ✅ Implementado (`logs/historial.log`)
- **CI (GitHub Actions) que ejecuta tests y sube reporte**: ✅ Implementado (`.github/workflows/test.yml`)

Notas:
- Encadenamiento de peticiones (opcional) no fue implementado explícitamente en los tests de ejemplo.

## Estructura del proyecto

- `page/`: Page Objects (login_page.py, inventario_page.py, cart_page.py, checkout_page.py, checkout_complete_page.py)
- `test/`: pruebas UI y API (`test_reqres.py` moved here)
- `utils/`: helpers (`helpers.py`, `example_csv.py`, `faker.py`)
- `data/`: archivos de datos (CSV/JSON)
- `reporte/`: `reporte.html` y `screenshots/`
- `logs/`: `historial.log`

## Cómo ejecutar

Ejecutar toda la suite (modo headless recomendado para CI):

```powershell
Set-Location 'After lab - EntregaFinal'
$env:HEADLESS='true'
C:/path/to/python.exe -m pytest -v
```

O ejecutarlo con el `python` del sistema:

```bash
HEADLESS=1 pytest -v
```

## Reportes y artefactos

- Reporte HTML: `reporte/reporte.html` (generado por `pytest-html`).
- Capturas: `reporte/screenshots/` (guardadas automáticamente al fallar).
- Logs: `logs/historial.log`.

Nota sobre capturas en el reporte:

- Cuando un test falla, el framework toma una captura y la guarda en `reporte/screenshots/`.
- Si ejecutás con `pytest-html` (configurado por defecto), la imagen se adjunta automáticamente al registro del test fallido y aparece embebida en `reporte/reporte.html` bajo la fila del test correspondiente.
- Ejemplo: ejecutá `pytest -q` con un fallo y abrí `reporte/reporte.html` para ver la imagen integrada junto al caso fallido.

## CI / GitHub Actions

El workflow `.github/workflows/test.yml` instala dependencias, ejecuta `pytest` y sube `reporte/reporte.html` como artifact.

## Recomendaciones / próximos pasos

- Si vas a mover este proyecto al repositorio final, conserva `logs/` y `reporte/` en `.gitignore` si no quieres subir artefactos.
- Puedes mejorar los tests de API añadiendo encadenamiento de peticiones y más validaciones de esquema.

---

Si querés, actualizo el `README` con más detalles (comandos para ejecutar tests individuales, ejemplos de uso de parametrización, o cómo conectar con GitHub Pages para publicar el reporte).
