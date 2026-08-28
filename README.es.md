# Everforest Dark Hard para Firefox

[English](README.md) | Español

Un tema limpio y estático para Firefox inspirado en la paleta Everforest Dark
Hard. Aporta superficies verde grisáceas profundas, texto cálido y acentos
naturales a la interfaz del navegador.

## Características

- Pestañas activas e inactivas con una línea de selección clara.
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
| Fondo principal | `#272E33` |
| Superficie | `#2E383C` |
| Superficie elevada | `#374145` |
| Superficie de control seleccionado | `#5D6A61` |
| Texto principal | `#D3C6AA` |
| Texto atenuado | `#859289` |
| Acento verde | `#A7C080` |
| Acento aqua/iconos | `#83C092` |
| Amarillo/atención | `#DBBC7F` |
| Rojo/error | `#E67E80` |

## Prueba local

1. Abre `about:debugging` en Firefox.
2. Selecciona **Este Firefox**.
3. Pulsa **Cargar complemento temporal**.
4. Selecciona `manifest.json` en este repositorio.
5. Abre `about:addons`, entra en **Temas** y activa el tema.

La instalación temporal se elimina al cerrar Firefox.

## Releases

Los releases se preparan después de fusionar en `main` una actualización de
versión:

1. Actualiza el campo `version` de `manifest.json` con `MAJOR.MINOR.PATCH`.
2. Abre **Actions → Release Firefox theme → Run workflow**.
3. Introduce la misma versión sin el prefijo `v`, por ejemplo `1.1.0`.
4. Marca **pre-release** únicamente si la versión aún no está lista para uso
   general.

El workflow valida el código, ejecuta `web-ext lint`, genera un `.xpi` limpio,
crea el tag correspondiente `v<version>`, sube el paquete y el checksum, y
genera las notas a partir de los pull requests fusionados. Es manual de forma
intencional para que los commits normales no creen releases innecesarios.

## Contribuciones

Las issues y los pull requests son bienvenidos. Para mantener los cambios
enfocados, incluye:

- una explicación breve de la mejora visual o de accesibilidad;
- capturas cuando el cambio afecte la interfaz del navegador;
- confirmación de que el tema continúa siendo estático y autocontenido;
- el resultado de `npx web-ext lint --source-dir .`.

No añadas scripts, permisos amplios, recursos remotos, analítica ni arte de
terceros sin documentar el motivo y su licencia.

Consulta [CONTRIBUTING.md](CONTRIBUTING.md) para el flujo de contribución.

## Desarrollo

El tema no contiene código ejecutable. Valida el código fuente con:

```bash
npx web-ext lint --source-dir .
```

El paquete distribuible se encuentra en `dist/`.

## Licencia y atribución

Los archivos del tema se distribuyen bajo la licencia MIT. La atribución de la
paleta está documentada en [NOTICE.md](NOTICE.md), y la licencia completa está
en [LICENSE](LICENSE).

El tema solo controla los colores de la interfaz de Firefox. Los favicons
externos, como el de GitHub, conservan su diseño original; las superficies de
pestaña y controles seleccionados se eligieron para mantener el contraste con
iconos oscuros.
