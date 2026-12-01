# AR Follow-up Tracker

Herramienta web **local** (un solo archivo HTML, sin servidor ni internet) para dar seguimiento a partidas abiertas de **cuentas por cobrar** a partir de un export de SAP (FBL5N).

> ⚠️ Este repositorio **no contiene datos reales**: ni clientes, ni importes, ni documentos. Todo lo incluido en `sample_data/` es ficticio y generado aleatoriamente.

## Qué hace

- Carga el export de SAP en Excel y lo lee **por nombre de encabezado** (no por posición de columna).
- Asigna nombre de cliente y empresa (Company Code) a cada partida usando un "Excel clientes".
- Permite escribir **comentarios de seguimiento** por partida; se conservan entre cargas semanales.
- Marca partidas **nuevas** y avisa de las que **no tienen comentario**.
- Pestañas por clase de documento: facturas, short/overpayments, pagos sin aplicar, notas de crédito, intercompañía, migrados y "Ya no abiertas" (comentarios de partidas ya cobradas).
- Filtros por texto, fecha, importe, empresa, moneda y estado del comentario; antigüedad en días con colores.
- Exporta la vista a Excel, y respalda/restaura los comentarios en JSON.

## Privacidad y seguridad de los datos

- **100 % local:** no hay backend, no hay llamadas de red, no se sube nada a ningún servicio. Los archivos se procesan en el navegador.
- Los datos y comentarios se guardan en el `localStorage` del navegador del equipo donde se usa.
- El `.gitignore` excluye Excel, CSV y JSON para evitar subir datos reales por accidente. **Nunca** hagas commit de exports reales ni de respaldos de comentarios.
- Los códigos de empresa (`1001`, `1002`) y nombres (`Company A/B`) son genéricos; ajústalos en `src/app.src.html` (constante `EMP` y función `companyOf`) para tu organización, **sin publicar esos cambios** si revelan información interna.

## Prueba rápida con datos de ejemplo

1. Abre `index.html` en Chrome o Edge (doble clic).
2. Pulsa **Cargar Excel clientes** → `sample_data/sample_customers.xlsx`.
3. Pulsa **Cargar archivo SAP (FBL5N)** → `sample_data/sample_sap_export.xlsx`.
4. Escribe comentarios en las filas, prueba filtros y **Exportar a Excel**.

Un cliente de ejemplo queda sin nombre a propósito para mostrar el aviso de "clientes faltantes".

## Formato esperado

**Export SAP** (la primera hoja; el encabezado puede no estar en la fila 1):
`Cuenta`, `Clase de documento`, `Nº documento`, `Fecha de documento`, `Importe en moneda doc.` (obligatorias); opcionales: `Cliente`, `Clave de referencia`, `Referencia`, `Asignación`, `Moneda`, `Texto`.

**Excel clientes:** `Customer`, `nombre 1`, `Company Code`.

La llave de cada comentario es `Cuenta | Nº documento | Empresa`, porque el número de documento por sí solo no es único.

## Estructura

```
index.html                  # herramienta lista para usar (generada)
src/app.src.html            # código fuente de la aplicación
src/xlsx.full.min.js        # SheetJS (Apache-2.0), incrustado al compilar
src/build.py                # regenera index.html
sample_data/                # generador y archivos de ejemplo ficticios
```

Para regenerar tras editar el código: `python src/build.py`.
Para regenerar los datos de ejemplo: `pip install openpyxl && python sample_data/generate_sample_data.py`.

## Limitaciones

- El export no trae fecha de vencimiento; la antigüedad se calcula desde la fecha del documento.
- Los comentarios viven en el navegador de cada equipo: usa **Respaldo comentarios** para moverlos o resguardarlos. No uses ventanas privadas ni borres los datos del navegador.

## Licencia

MIT (ver `LICENSE`). Incluye [SheetJS Community Edition](https://sheetjs.com), bajo Apache-2.0.
