# Everforest Dark Hard for Firefox

Un tema estático, limpio y privado para Firefox basado en la paleta
Everforest Dark Hard que ya utilizas en Ghostty, Sublime Text y Codex.

## Características

- Pestaña activa, pestañas inactivas y línea de selección.
- Barra de navegación, URL y estados de enfoque.
- Botones, iconos, separadores y estados de atención.
- Menús emergentes y elementos resaltados.
- Panel lateral y nueva pestaña.
- Esquema oscuro para la interfaz y las páginas internas compatibles.
- Sin JavaScript, permisos, conexiones externas ni recopilación de datos.

## Paleta

| Rol | Color |
| --- | --- |
| Fondo profundo | `#1E2326` |
| Fondo principal | `#272E33` |
| Superficie | `#2E383C` |
| Superficie elevada | `#374145` |
| Texto principal | `#D3C6AA` |
| Texto atenuado | `#859289` |
| Verde/acento | `#A7C080` |
| Aqua/iconos | `#83C092` |
| Amarillo/atención | `#DBBC7F` |
| Rojo/error | `#E67E80` |

## Prueba local

1. Abre `about:debugging` en Firefox.
2. Selecciona **Este Firefox**.
3. Pulsa **Cargar complemento temporal**.
4. Selecciona `manifest.json` en este repositorio.
5. Abre `about:addons`, entra en **Temas** y activa el tema.

La carga temporal se elimina al cerrar Firefox. Para una instalación permanente
en Firefox Release o Beta, el paquete debe estar firmado por Mozilla.

## Publicación personal en AMO

La primera publicación prevista es **self-distribution / unlisted**. En AMO:

1. Abre **Submit a New Theme** desde el Add-on Developer Hub.
2. Sube el paquete `.xpi` generado en `dist/`.
3. Usa `amo-metadata.json` para completar el resumen, descripción, categoría,
   licencia y notas para revisores.
4. Descarga el `.xpi` firmado por Mozilla y conserva el mismo identificador en
   futuras versiones.

El correo de soporte se introduce manualmente en AMO y no forma parte del
paquete ni del código.

## Desarrollo

El tema no contiene código ejecutable. Para validar los archivos:

```bash
npx web-ext lint --source-dir .
```

La atribución y las condiciones de uso están en [NOTICE.md](NOTICE.md) y
[LICENSE](LICENSE).
