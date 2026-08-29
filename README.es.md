# Everforest Dark Hard para Firefox

[English](README.md) | Español

Un tema estático y pulido para Firefox inspirado en la paleta Everforest Dark
Hard. Aporta superficies verde grisáceas profundas, texto cálido y acentos
naturales discretos a la interfaz del navegador sin modificar las páginas web
ni ejecutar código.

## Vista previa visual

![Vista general de Everforest Dark Hard](docs/screenshots/firefox-theme-overview.png)

El tema utiliza un verde Everforest claro para la pestaña activa, de modo que
los favicons externos oscuros se distingan con facilidad mientras el resto del
navegador conserva una apariencia oscura y serena.

![Pestaña activa y favicon oscuro](docs/screenshots/firefox-theme-dark-favicon.png)

Las capturas son imágenes reales de Firefox creadas con un perfil de prueba
limpio. No contienen datos personales de navegación y solo forman parte de la
documentación; no se incluyen en el XPI distribuible.

## Características

- Pestañas activas e inactivas con un estado seleccionado de alto contraste.
- Barra de navegación, barra de direcciones y estados de foco y selección.
- Botones, iconos, separadores y estados de carga y atención.
- Menús emergentes y elementos resaltados.
- Superficies del panel lateral y de la nueva pestaña.
- Esquema oscuro para la interfaz de Firefox y páginas internas compatibles.
- Sin JavaScript, permisos, conexiones externas ni recopilación de datos.

## Paleta

| Rol | Color |
| --- | --- |
| Fondo profundo | `#1E2326` |
| Ventana inactiva | `#272E33` |
| Fondo principal | `#272E33` |
| Superficie | `#2E383C` |
| Superficie elevada | `#374145` |
| Control en hover | `#56635B` |
| Control presionado | `#3C4841` |
| Pestaña activa | `#A7C080` |
| Texto e indicador de pestaña activa | `#1E2326` |
| Texto principal | `#D3C6AA` |
| Texto atenuado | `#859289` |
| Acento aqua/carga | `#83C092` |
| Amarillo/atención | `#DBBC7F` |
| Rojo/error | `#E67E80` |

## Prueba local

1. Abre `about:debugging` en Firefox.
2. Selecciona **Este Firefox**.
3. Pulsa **Cargar complemento temporal**.
4. Selecciona `manifest.json` en este repositorio.
5. Abre `about:addons`, entra en **Temas** y activa el tema.

La instalación temporal se elimina al cerrar Firefox.

## Validación y desarrollo

El tema no contiene código ejecutable. Ejecuta la validación local completa con:

```bash
python3 scripts/validate_theme.py
npx --yes web-ext@10.6.0 lint --source-dir . --ignore-files 'scripts/**' 'docs/**' 'dist/**'
bash scripts/package_theme.sh /tmp/everforest-dark-hard-for-firefox.xpi
```

El validador comprueba el manifiesto, el contraste de colores, las dimensiones
de los iconos, los metadatos PNG, las capturas de documentación y la ausencia
de URLs externas o permisos ejecutables. El script de empaquetado crea un XPI
mínimo con `manifest.json` en la raíz.

## Releases

Los releases se preparan después de fusionar en `main` una actualización de
versión:

1. Actualiza el campo `version` de `manifest.json` con `MAJOR.MINOR.PATCH`.
2. Abre **Actions → Release Firefox theme → Run workflow**.
3. Introduce la misma versión sin el prefijo `v`, por ejemplo `1.0.2`.
4. Marca **pre-release** únicamente si la versión aún no está lista para uso
   general.

El workflow valida el código, ejecuta las mismas comprobaciones que CI, genera
un XPI limpio, crea el tag correspondiente `v<version>`, sube el paquete y el
checksum, y genera las notas a partir de los pull requests fusionados. Es
manual de forma intencional para que los commits normales no creen releases
innecesarios.

## Contribuciones

Las issues y los pull requests son bienvenidos. Para mantener los cambios
enfocados, incluye:

- una explicación breve del motivo visual, de usabilidad o de accesibilidad;
- capturas cuando el cambio afecte la interfaz del navegador;
- confirmación de que el tema continúa siendo estático y autocontenido;
- los resultados de `python3 scripts/validate_theme.py` y del comando completo de `web-ext lint` anterior.

No añadas scripts al XPI, permisos amplios, recursos remotos, analítica ni arte
de terceros sin documentar el motivo y su licencia.

Consulta [CONTRIBUTING.md](CONTRIBUTING.md) para el flujo de contribución.

## Licencia y atribución

Los archivos del tema se distribuyen bajo la licencia MIT. La atribución de la
paleta está documentada en [NOTICE.md](NOTICE.md), y la licencia completa está
en [LICENSE](LICENSE).

El tema solo controla los colores de la interfaz de Firefox. Los favicons
externos, como el de GitHub, conservan su diseño original; la superficie de la
pestaña activa está diseñada para mantener el contraste con iconos oscuros.
