# Contribuciones

Gracias por ayudar a mejorar Everforest Dark Hard para Firefox.

## Pull requests

1. Crea un fork del repositorio y una rama enfocada.
2. Limita los cambios al tema de Firefox y su documentación.
3. Explica el motivo visual, de usabilidad o de accesibilidad.
4. Incluye capturas para los cambios de interfaz cuando sea posible.
5. Ejecuta `python3 scripts/validate_theme.py` y `npx --yes web-ext@10.6.0 lint --source-dir . --ignore-files 'scripts/**' 'docs/**' 'dist/**'`; indica ambos resultados.
6. Abre un pull request con un resumen breve y las notas de prueba.

El tema debe continuar siendo estático y autocontenido. No añadas JavaScript al
XPI, permisos innecesarios, recursos remotos, analítica ni arte sin licencia.
Las capturas de documentación deben estar en `docs/screenshots/` y no se
empaquetan.

Para la documentación en inglés, consulta [CONTRIBUTING.md](CONTRIBUTING.md).
