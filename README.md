# Mi Cancha · Solo jugadores

Aplicación pública para formación U11/U13/U15/U17 y juveniles avanzados/mayores. Sin cuentas, contraseñas ni panel del entrenador. **No incluye las 540 sesiones de equipo ni documentos internos o privados.**

## Actualización: carga de rutina en tabla

En **Planilla de cancha**, la carga ahora se hace en una sola tabla. No hay que ingresar metros ni pasar por un formulario para cada serie.

| P. | Zona | Plan | I | C | % |
|---|---|---:|---:|---:|---:|
| Número del dibujo | Tipo y ubicación | Previsto, no realizado | Intentos reales | Convertidos | Automático |

- El dibujo muestra P1–5 dobles, P6–10 triples y P11 libres. Es esquemático, no una ubicación reglamentaria cuantificada.
- Tocá un punto activo para enfocar su fila.
- Por defecto se ven solo los puntos del recorrido. **Ver los 11 puntos** muestra también los que no corresponden; esos campos quedan deshabilitados.
- Los campos empiezan vacíos: no se inventan intentos realizados a partir del plan.
- Dejá vacío lo no realizado. Si hubo intentos y cero convertidos, ingresá C=0. Sin intentos, no hay porcentaje.
- **Guardar tabla** confirma todas las filas válidas juntas. Si una fila está mal, no se guarda parcialmente ninguna.
- Guardar de nuevo actualiza las mismas filas, sin duplicarlas. Vaciar una fila guardada y confirmar su eliminación la quita solo de esa tabla.
- **Nueva tabla** abre otra sesión, sin borrar la anterior.
- La fecha es común a la tabla. Estado, oposición y nota están en un desplegable; no escribir nombres ni datos médicos.
- **Releer guardado** permite descartar el borrador con confirmación. Si otra pestaña o una importación cambió la sesión, el guardado no la sobrescribe automáticamente.
- **Imprimir / PDF** imprime la tabla y cancha actuales, indicando BORRADOR si todavía no está confirmada.
- Los resúmenes separan dobles, triples, campo y libres. No se promedian porcentajes de filas ni se mezclan libres y campo.

Las ocho rutinas del módulo avanzado también abren esta tabla al elegir **Cargar rutina en tabla**. Se distribuyen sus intentos previstos por los mismos puntos de referencia.

### Recorridos de cancha

| Recorrido | T2 | T3 | TL | Hasta |
|---|---:|---:|---:|---:|
| U11 integrado a práctica | 15 | 0 | 6 | 21 |
| U13 control | 15 | 0 | 10 | 25 |
| Juvenil Técnica 30 | 20 | 0 | 10 | 30 |
| Juvenil Transferencia 40 | 20 | 10 | 10 | 40 |
| Mayores Control 60 | 25 | 25 | 10 | 60 |
| Mayores Referencia 125 | 50 | 50 | 25 | 125 |

Son propuestas ajustables, no mínimos ni extras automáticos. U11 sin extras por defecto; en doble categoría coordinar carga total. La referencia 125 requiere confirmación y se reserva a una evaluación puntual acordada para mayores preparados. No es rutina diaria. Un triple requiere la línea real de la categoría y ejecución estable, no solo elegir la etiqueta T3.

El gesto y la calidad mandan: activación progresiva, series cortas, pausas y cierre. Reducir o terminar antes si cae la calidad. Dolor, mareo, enfermedad o fatiga inusual: parar y avisar. La app no reemplaza supervisión ni programación del equipo.

## Historial anterior y respaldo v2

Se conserva la clave local `cancha-shooting-v1` para no separar el historial del mismo navegador y dominio. El nombre de la clave no es la versión del archivo.

- Se leen respaldos JSON **v1 y v2**. Los nuevos se exportan como **v2**.
- Los registros nuevos sin medida usan `distance: null`: **no se inventa 0 metros**. Los datos de distancia de registros anteriores se conservan tal como estaban en JSON, aunque la carga nueva no los pide.
- Una sesión anterior por series se puede consultar como referencia, pero queda **solo lectura en la tabla**. Para una sesión nueva, usar Nueva tabla. Las series originales continúan disponibles en el historial para edición individual.
- Las filas nuevas se identifican con protocolos `-tabla-v2`, separados de los ejercicios anteriores.
- Las versiones antiguas de la app no conocen el respaldo v2: para restaurarlo se necesita esta versión o una posterior compatible.
- El registro por series anterior sigue como opción secundaria; no exige introducir metros para una carga nueva. Al editar una serie antigua se conserva su medición histórica sin reemplazarla por cero.
- Las comparaciones sin ubicación cuantificada son **orientativas**: verificá los mismos puntos, aro, balón, recepción, oposición y estado. No prueban por sí solas mejora estable.

### Borradores

Las entradas de la tabla se guardan como **borrador local separado**, bajo `mi-cancha-tabla-borradores-v2`, cuando el navegador lo permite. El aviso Borrador pendiente significa que **todavía no son registros confirmados**.

El caché conserva hasta 60 vistas/borradores recientes. Cambiar de recorrido, abrir otro módulo o recargar puede recuperar lo cargado, pero no es garantía frente a borrado del navegador, cuota de almacenamiento, cambio de origen o uso de otro dispositivo. Los borradores no se incluyen en el JSON de registros: usar Guardar tabla antes de respaldar. Si el almacenamiento falla, aparece **EN MEMORIA**; no cerrar sin confirmar y exportar el historial.

Un borrador no sincroniza pestañas ni dispositivos. Cada dispositivo tiene sus propios datos; no hay cuentas ni nube. Otra persona que use el mismo navegador puede verlos. Usar un perfil de navegador por jugador; no mezclar compañeros.

## Otras funciones conservadas

- Formación por etapa, temporada/vacaciones y material, con rutinas y fichas anteriores.
- Biblioteca ampliada: **64 ejercicios diferentes en ocho técnicas**: manejo, pase, pies, tiro, tiro tras bote, finalizaciones, defensa y rebote. U11/U13 ven una selección adaptada. Cada ficha incluye ejecución, consigna, dosis orientativa, versión fácil, progresión y variante sin aro.
- Buscador por técnica y organización, búsqueda que tolera tildes y selección local de hasta tres opciones. No equivale a hacer las tres: elegir 1–2 dentro de la carga acordada.
- **10 videos externos de referencia**, con filtros, reproductor a demanda y enlace original. Requieren internet. Se consultaron páginas y metadatos, no hubo revisión audiovisual completa: revisión del entrenador antes de prescribir. Las fichas son propuestas propias, no demostraciones exactas ni transcripciones de esos videos.
- No se carga un reproductor hasta pedirlo. Al reproducir o abrir un enlace se aplican las condiciones del proveedor; puede haber anuncios, consentimiento o restricciones. No se redistribuyen videos de terceros.
- Estadísticas ponderadas, historial, JSON y CSV. CSV sirve para análisis externo, no para restaurar la app.
- Recursos: nueva planilla PDF de siete páginas y Excel con seis tablas vacías y cancha, ambos sin columna de metros. Los recursos anteriores por series se conservan identificados como anteriores.

## Publicar o actualizar Streamlit

Publicación existente compartida por el usuario: https://jugadoresbasqeutlaescuelita.streamlit.app/

**No se modificó esa publicación desde esta conversación.** Para aplicar la nueva carga, reemplazar los archivos en el mismo repositorio conectado a Streamlit y confirmar los cambios. No hace falta crear otra app ni cambiar la URL.

1. Exportá el JSON de tus registros actuales y guardá copia del código anterior.
2. Descomprimí `Mi_Cancha_Jugadores_Streamlit_Tabla.zip`.
3. Subí el contenido al mismo nivel del proyecto anterior: `app.py` debe quedar donde apunta la configuración de Streamlit. No subir solo el ZIP ni una carpeta contenedora extra.
4. Reemplazá `app.py`, `assets/`, `recursos/`, `.streamlit/config.toml` y demás archivos de la distribución.
5. Confirmá los cambios en la rama que usa tu app. Streamlit normalmente vuelve a ejecutarla; si hace falta, usar Reboot app y recargar el navegador.
6. Verificá el diseño y carga en computadora y celular. En el navegador habitual comprobá el historial; una ventana privada no comparte esos datos.

Una publicación nueva usa repositorio público, `app.py` como entrada, Python 3.13 si está disponible y `requirements.txt`. No requiere Secrets, credenciales ni Drive. No subir datos personales, JSON de respaldo o Excel completado al repositorio público.

La interfaz de Streamlit usa menú superior, sin sidebar, y seis accesos dentro de la app. En móvil hay dos filas de tres accesos. Los avisos extensos están en desplegables, con los cuidados esenciales visibles. La URL real está precargada en Compartir / QR; probar siempre el enlace generado en otro teléfono antes de imprimir.

## HTML sin conexión y web instalable

`assets/jugadores.html` es la app completa autónoma, también entregada como `Mi_Cancha_Solo_Jugadores.html`. Trae fichas, cálculos, cancha y las dos nuevas descargas PDF/Excel integradas; no usa CDNs. Los videos externos sí necesitan conexión. En algunos teléfonos el visor de archivos no ejecuta HTML: abrir en un navegador compatible o usar la app publicada.

`docs/` contiene la distribución instalable opcional para un sitio estático HTTPS, con manifiesto, íconos y service worker. Puede publicarse en GitHub Pages desde la carpeta `/docs`. Abrir una vez con conexión y comprobar modo avión antes de depender del caché. No es un APK ni una app de tienda. Streamlit sigue necesitando conexión; la carpeta docs no convierte Streamlit en una app offline.

Caché de esta versión: `mi-cancha-jugadores-tabla-v5`. Una instalación desconectada no recibe actualizaciones hasta reconectarse. Cambiar de dominio, navegador o archivo no traslada registros automáticamente: exportar JSON en origen e importar en destino. Los favoritos de técnica y los borradores no viajan en ese respaldo.

## Excel y PDF

El PDF contiene guía y seis hojas vacías A4 apaisadas. El Excel tiene LEEME y seis pestañas: duplicar una para otra fecha, sin mezclar sesiones o jugadores. Celdas celestes para I y C, porcentaje automático, validaciones y controles. Las fórmulas requieren recálculo en Excel o un programa compatible; no se precalcularon aquí. La validación no reemplaza revisar datos pegados.

Excel y app son independientes: no se sincronizan ni se importa el Excel en la app. Los archivos completados quedan fuera del repositorio público.

## Archivos y pruebas

- `app.py`: entrada Streamlit, solo jugadores.
- `assets/jugadores.html`: distribución autónoma integrada.
- `assets/shooting_core.js`: cálculos y validación v1/v2 para pruebas.
- `assets/planilla_core.js`, `assets/planilla_config.json`: puntos, distribución y recorridos para pruebas.
- `assets/biblioteca_tecnica.json` y `assets/biblioteca_tecnica.html`: catálogo y biblioteca autónoma previa al pulido del contenedor integrado.
- `recursos/`: PDF y Excel para jugadores.
- `docs/`: web instalable opcional.
- `tests/`: pruebas automatizadas; `PRUEBAS.txt`: resultados y alcance.

Los catálogos están embebidos en el HTML integrado y la PWA: cambiar solo un JSON no reconstruye esas distribuciones. Esta entrega ya está compilada con los cambios.

```bash
python -m pip install -r requirements.txt
streamlit run app.py
python -m unittest discover -s tests -v
node tests/test_shooting_core.cjs
node tests/test_planilla_core.cjs
node tests/test_table_v2.cjs
```

Los tutoriales de video anteriores siguen explicando los módulos generales, pero su secuencia de carga por series fue reemplazada por esta tabla. Para el flujo actual, seguir estas instrucciones y los rótulos de la app.
