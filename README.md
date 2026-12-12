# 🏀 Mi Cancha — Solo jugadores

App separada del proyecto del entrenador. **Formación + alto rendimiento + registro de lanzamiento**, sin cuentas ni contraseña. El contenido puede publicarse en GitHub.

**No incluye** las 540 sesiones de equipo, visor de entrenador, proyecto institucional, informes de Drive, listas ni datos personales. No están ocultos: no forman parte de este paquete.

## Qué tiene

- **Formación:** U11/U13/U15/U17, con/sin aro y temporada/vacaciones. 32 fichas y 16 recorridos.
- **Alto rendimiento:** juveniles avanzados U15/U17 y mayores, con 16 fichas técnicas y 8 rutinas de lanzamiento. No significa sumar carga automáticamente.
- **Mis porcentajes:** series reales, aciertos/intentos, TL/T2/T3 separados, mapa por zona y evolución en condiciones comparables.
- **Registro:** edición, borrado, respaldo JSON y exportación CSV.
- **Ejercicios por técnica:** 64 fichas nuevas, ocho por técnica, con buscador, organización con/sin compañero, variantes sin aro, progresiones y selección local de hasta tres opciones.
- **Videos:** 10 referencias externas con filtros, propósito de observación, advertencias, reproductor a demanda y enlace a la plataforma original. Requieren internet; no se afirma revisión audiovisual completa.
- **Planilla de cancha:** 11 posiciones numeradas, seis recorridos adaptados, serie guiada o carga tocando un punto, resumen por sesión e impresión de lo registrado.
- **Recursos:** nueva planilla numerada PDF (guía + seis hojas), Excel con seis pestañas y cálculos, más recursos anteriores. Las dos nuevas descargas están integradas también en el HTML offline.
- HTML autónomo descargable y versión web instalable opcional.

U11/U13 usan Formación. La app no los deriva al trabajo avanzado ni al registro por defecto. Los perfiles de entrenamiento no son cuentas ni clasificación oficial de talento. Mayores usa el recorrido avanzado adaptándolo al nivel real.

## 1. Publicar en Streamlit

1. Descomprimí `Mi_Cancha_Solo_Jugadores_Streamlit.zip`.
2. Creá un **nuevo repositorio público** en GitHub para esta app independiente.
3. Subí el contenido descomprimido, no el ZIP. `app.py` debe quedar en la raíz.
4. En https://share.streamlit.io/ elegí **Create app**, el repositorio y su rama principal; archivo de entrada: **`app.py`**.
5. Usá Python **3.13** si está disponible. **No requiere Secrets, contraseña ni Drive.**
6. Elegí Deploy y comprobá acceso público desde otro teléfono.

Si reutilizás un repositorio anterior, **borrá sus archivos del entrenador**. Subir nuevos archivos no elimina los viejos. Para separación real se recomienda repositorio nuevo; si los archivos viejos ya estuvieron públicos, borrarlos del último commit no los retira del historial ni de copias ajenas.

El menú horizontal superior de esta versión tiene únicamente **Mi entrenamiento**, **Recursos** y **Compartir / QR**. No hay barra lateral ocupando espacio de entrenamiento. En Mi entrenamiento se elige etapa, momento y material; luego Formación, Ejercicios por técnica, Videos, Alto rendimiento, Planilla de cancha o Mis porcentajes.

Streamlit requiere conexión. El usuario compartió su publicación existente: https://jugadoresbasqeutlaescuelita.streamlit.app/ . Se revisó esa versión, pero **no se modificó la publicación desde esta sesión**. Para aplicar la mejora visual, reemplazar los archivos del mismo repositorio siguiendo `ACTUALIZAR_DISENO_STREAMLIT.md`. La vista previa de Arena sigue siendo temporal.

## 2. Usar el HTML sin conexión

Abrí `assets/jugadores.html` en un navegador compatible, o descargalo desde Recursos de la app Streamlit. También se entrega por separado como `Mi_Cancha_Solo_Jugadores.html`.

La app HTML trae los textos, rutinas, cálculos y gráficos integrados; no usa CDNs. No necesita Python ni servidor. Los enlaces a videos externos sí requieren internet. En teléfonos, abrir un HTML descargado depende de las restricciones del sistema/navegador; si el visor de archivos no ejecuta JavaScript, usar la app publicada en el navegador.

**Un archivo HTML no es un APK ni se instala como app de tienda.** Para una instalación web, usar la opción siguiente.

## 3. Instalar en pantalla de inicio: web estática opcional

La carpeta **`docs/`** contiene otra distribución de la misma app: `index.html`, manifiesto, íconos y service worker. No contiene registros de jugadores. No depende de Streamlit.

Con el repositorio público en GitHub:

1. Abrí **Settings → Pages**.
2. Elegí despliegue desde una rama, la rama que subiste y carpeta **`/docs`**.
3. Guardá y esperá la dirección HTTPS que GitHub Pages te asigne. No uses el enlace de GitHub al código.
4. Abrí esa dirección desde el teléfono, esperá a que cargue y probá recargar antes de desconectar internet.
5. Android/Chrome compatible: puede aparecer **Instalar en este dispositivo** o la opción de instalación del navegador.
6. iPhone/Safari: usar **Compartir → Agregar a pantalla de inicio** si está disponible.
7. Verificá personalmente el modo avión después de la primera carga. Videos externos no funcionan offline.

La instalación y las opciones exactas dependen del navegador. El service worker solo se registra en la web HTTPS abierta como página principal, no dentro del iframe de Streamlit ni al abrir `file://`. La app Streamlit no se convierte en PWA offline por incluir estos archivos.

Si actualizás la web, verificá la versión y el caché del navegador; no prometas que un teléfono desconectado recibirá cambios nuevos. Cambiar la URL del sitio puede separar el historial.

## 4. Registros personales y privacidad

El contenido es público; **los registros personales de tiro no se suben al servidor ni a GitHub**. Se guardan en localStorage del navegador cuando está disponible. El almacenamiento de preferencias solo recuerda etapa, momento y programa, no nombres.

- No hay cuentas, nube, sincronización ni envío automático al entrenador.
- Otra persona que use el mismo navegador puede ver los datos. Usar un perfil de navegador por jugador; no mezclar compañeros en el mismo historial.
- No ingresar nombres, información médica ni notas sensibles.
- **JSON**: respaldo completo para restaurar o trasladar a otro dispositivo/dominio. La importación combina identificadores y evita duplicados; ante conflicto conserva la versión local.
- **CSV**: análisis externo, no restauración. El CSV incluye los registros del historial completo.
- La planilla Excel es independiente: no sincroniza con la app. Guardar el Excel completado fuera del repositorio público.
- Si se bloquea almacenamiento, hay aviso **EN MEMORIA**: exportar JSON antes de cerrar o recargar.
- Modo privado, borrar datos del sitio, cambiar de navegador, dominio, Streamlit a GitHub Pages o HTML descargado **no traslada los registros**. Exportar e importar JSON. En un mismo dominio y navegador pueden compartirse datos locales entre rutas.
- Solo se guardan las series confirmadas con Guardar; un formulario sin guardar puede perderse al cambiar de etapa/material/programa o recargar.

## 5. Porcentajes que se pueden interpretar

Porcentaje = suma de aciertos / suma de intentos × 100. No se promedian porcentajes de series. TL, T2 y T3 van separados; campo combina solo T2+T3. Sin intentos, se muestra sin dato.

La comparación agrupa mismo perfil, ámbito, protocolo, estado, presión, tipo, zona y distancia declarada. Revisar además aro, balón y método de pase. Muestras pequeñas fluctúan; una diferencia se describe en puntos porcentuales, no prueba mejora estable ni crea un ranking. No inventar aciertos ni contar gestos sin aro.

## 6. Enlaces y QR

**Streamlit:** en Compartir / QR, pegar la URL real publicada y elegir recorrido. El código abre una selección, nunca incluye registros personales. Escanear desde otro teléfono antes de imprimir.

**Web instalable:** usar **Copiar enlace del recorrido** dentro de la web publicada. Sus enlaces usan un fragmento `#` con la selección; no contienen porcentajes personales. Para un QR de la web, codificar ese enlace y probarlo. El generador de la sección Streamlit produce enlaces para Streamlit, no para la web estática.

La dirección pública compartida por el usuario está precargada en Compartir / QR. El generador permite crear un QR de cada recorrido; comprobar el enlace en otro teléfono antes de imprimir. No se modificaron cuentas ni publicaciones desde esta sesión.

## 7. Archivos

```text
app.py                         # Streamlit, solo jugadores
requirements.txt
.streamlit/config.toml
.gitignore
assets/jugadores.html          # app autónoma sin red
assets/shooting_core.js        # cálculos/validación, para pruebas
recursos/                      # Excel y PDF para jugadores
    Planilla_de_cancha_y_rutinas.pdf
    Planilla_de_cancha_registro.xlsx
    Lanzamiento_y_seguimiento.xlsx
    Guia_lanzamiento_y_registro.pdf
    Biblioteca_individual.pdf
docs/                          # web instalable opcional (GitHub Pages)
    index.html
    manifest.webmanifest
    sw.js
    icon-192.png
    icon-512.png
tests/
```

No subir datos de prueba ni respaldos personales. `.gitignore` ayuda a evitar secretos y archivos de respaldo comunes; revisar cada carga antes de confirmar.

## 8. Ejecutar y probar localmente

```bash
python -m pip install -r requirements.txt
streamlit run app.py
python -m unittest discover -s tests -v
# Opcional si tenés Node.js:
node tests/test_shooting_core.cjs
node tests/test_planilla_core.cjs
```

Probado con Python 3.13 y Streamlit 1.68.0. El Excel requiere recálculo al abrir en Excel o software compatible; Python no precalcula resultados.

Las propuestas no reemplazan programación del equipo, supervisión ni evaluación individual. Dolor, enfermedad, mareo o fatiga inusual: parar y avisar. U11 sin extras por defecto; coordinación de doble categoría y pausas anuales reales.

## 9. Nueva rutina y planilla numerada

Inspirada en la organización del PDF compartido por el usuario: P1–5 dobles, P6–10 triples y P11 libres. Diseño propio, sin vínculo ni aval del campus de la referencia. Las ubicaciones son esquemáticas; siempre registrar distancia real y usar la clasificación reglamentaria del tiro.

| Recorrido | T2 | T3 | TL | Hasta | Minutos orientativos |
|---|---:|---:|---:|---:|---|
| U11 integrado | 15 | 0 | 6 | 21 | 15–20 |
| U13 control | 15 | 0 | 10 | 25 | 20–25 |
| Juvenil Técnica 30 | 20 | 0 | 10 | 30 | 20–25 |
| Juvenil Transferencia 40 | 20 | 10 | 10 | 40 | 25–30 |
| Mayores Control 60 | 25 | 25 | 10 | 60 | 30–40 |
| Mayores Referencia 125 | 50 | 50 | 25 | 125 | 45–60 |

Son propuestas didácticas ajustables, no mínimos obligatorios ni cargas validadas para cada jugador. Se integran o sustituyen carga del club; no se suman automáticamente. La de 125 requiere confirmación previa y se reserva a una evaluación puntual acordada para mayores preparados, no a una rutina diaria. T3 juvenil solo si el entrenador lo habilita y la ejecución es estable.

Cada recorrido incluye objetivo, ejecución, consigna y progresión. Activación progresiva de 4–6 minutos, dos series cortas por posición activa, libres intercalados, pausas de 30–60 segundos o más y cierre de 2 minutos. Se termina antes si cae la calidad. Si cambiás la ejecución, oposición o distancia, registrá condiciones diferentes: no interpretes el resultado como mejora del mismo test.

**Uso:** abrir Planilla de cancha → elegir recorrido → Empezar recorrido guiado → completar distancia, intentos reales y convertidos → Guardar serie. La cancha se actualiza con cada registro. Volver a Planilla para revisar o imprimir; tocar un punto permite agregar una serie a la sesión seleccionada (también a una pasada, por eso hay que comprobar su fecha). Para un día nuevo, iniciar recorrido. Tras recargar se muestra una sesión registrada reciente; elegí otra desde el selector. El recorrido elegido vuelve a su opción inicial al reconstruir la vista; se conservan todas las series guardadas.

U11/U13 mantienen la sección Formación, sin acceso automático al programa avanzado. Ahora pueden abrir expresamente su **Planilla de cancha adaptada**, con acompañamiento adulto. No se usan rankings ni porcentajes como diagnóstico de talento. Los nuevos registros añaden perfiles Formación U11/U13 al mismo formato JSON v1. Para importar respaldos con esos perfiles, usar esta versión actualizada; las versiones anteriores no los reconocen. El historial avanzado anterior sigue siendo compatible. CSV/JSON exportan todos los perfiles; borrar todo también borra todos.

El Excel es independiente, vacío, con entradas celestes y controles por fila. Duplicar la pestaña para otra sesión; no mezclar fechas ni jugadores. Sus fórmulas no se precalculan aquí: requieren Excel o un programa compatible. Los controles de validación no sustituyen revisar datos pegados. El PDF trae hojas vacías y se imprime en A4 apaisado. Desde la app se puede imprimir el estado de una sesión registrada; permitir la ventana emergente y elegir Imprimir / guardar PDF.

Si actualizás una instalación anterior: exportá JSON antes, mantené el dominio si querés conservar el almacenamiento, cargá los nuevos archivos y recargá con conexión. El service worker usa un caché de versión nueva. La descarga HTML nueva no incorpora tus registros: siguen en el navegador o se trasladan con JSON.

## 10. Biblioteca técnica ampliada y videos

Se añadieron **64 ejercicios diferentes**, además de las fichas anteriores. Ocho por área:

1. Manejo y cambios de ritmo.
2. Pase y recepción.
3. Pies, paradas y pivotes.
4. Tiro y tiros libres.
5. Tiro tras bote.
6. Finalizaciones.
7. Defensa individual.
8. Rebote y primer pase.

Las 64 están disponibles en U15/U17 y mayores como opciones adaptables, no como tareas obligatorias. U11/U13 muestran una selección más simple. La edad por sí sola no acredita nivel ni tolerancia: supervisión y ajuste individual siempre. El triple de la biblioteca se limita a U15/U17/mayores y exige autorización y ejecución estable desde la línea real.

Cada ficha tiene ejecución, consigna observable, versión fácil, progresión, dosis orientativa, material y variante sin aro. Las fichas propias no son transcripciones ni demostraciones exactas de los videos. La alternativa sin aro es coordinación, no precisión, rebote real ni porcentaje. Los ejercicios con compañero requieren espacio seguro y la cantidad de participantes indicada en su explicación; con trabajo a solas no se simula una lectura defensiva real.

Usar **Ejercicios por técnica** y filtrar técnica, búsqueda o trabajo sin/con compañero. La búsqueda tolera tildes. **Elegir esta ficha** guarda hasta tres opciones en el navegador, bajo una clave independiente del historial de tiro. No equivale a hacer las tres: elegir 1–2 dentro de la carga acordada. Los favoritos no se exportan en el JSON de lanzamiento. Si el navegador bloquea almacenamiento aparece EN MEMORIA. El botón de impresión imprime las fichas visibles (incluye los detalles); usar Ver más si se necesita otra tanda.

La biblioteca anterior en PDF se conserva como recurso previo; la ampliación de 64 fichas está en la app y se puede imprimir desde su sección. No se suman todas las fichas ni sus dosis al entrenamiento habitual o a la planilla de lanzamiento.

**Videos** abre diez referencias con filtros por técnica, búsqueda y selección orientativa por etapa. La edad sugerida es criterio de la app, no certificación del autor. Se consultaron las páginas, descripción y metadatos; no hubo revisión audiovisual completa. El entrenador debe revisar el contenido antes de prescribir. El propósito de observación es una propuesta de la app, no un análisis de cuadros visualizados.

El reproductor se carga únicamente al pulsar Cargar reproductor; al abrir otro, filtrar o volver a las fichas se descarga el anterior. No hay autoplay programado. YouTube usa el dominio de inserción youtube-nocookie.com, sin prometer ausencia de tratamiento de datos al interactuar. Vimeo se carga desde su reproductor oficial. Si el proveedor bloquea inserción, pide consentimiento o no permite reproducir en un HTML local, usar Abrir en YouTube/Vimeo. No se descargaron ni redistribuyeron videos, ni se garantiza disponibilidad futura. Los metadatos, textos y fichas funcionan offline; el video externo necesita internet.

Si una ficha de tiro tras bote no tiene video específico catalogado, Videos relacionados muestra bases generales de tiro con una advertencia expresa: no son una demostración exacta de esa variante. Las consignas defensivas y adaptaciones de la app prevalecen sobre reglas tácticas distintas que aparezcan en referencias externas.

Datos editables: `assets/biblioteca_tecnica.json`; versión compilada autónoma `assets/biblioteca_tecnica.html`. Cambiar solo el JSON no reconstruye por sí mismo la app HTML ni la PWA: estas distribuciones traen el catálogo embebido. Para este paquete ya están actualizadas. Sin alterar el registro `cancha-shooting-v1` ni agregar archivos del entrenador. Nuevo caché PWA `mi-cancha-jugadores-visual-v4`.

### Referencias audiovisuales consultadas

| Referencia | Autor/canal | Duración | Página original |
|---|---|---|---|
| Tiro elemental | jgbasket | 02:15 | https://www.youtube.com/watch?v=Eha46q75YEc |
| Tiro y trabajo de pies | coachwarrior | 01:48 | https://www.youtube.com/watch?v=e9AbF6kBW1o |
| Dos balones, bote y palmeos | jgbasket | 00:12 | https://www.youtube.com/watch?v=c3DJGrhVuMY |
| Escuela de jugones, Reto Pelochi | jgbasket | 03:30 | https://www.youtube.com/watch?v=dCtFyS3-bzs |
| Minibasket, bote, finalizaciones y pases | jgbasket | 03:51 | https://www.youtube.com/watch?v=miDpti4IuLY |
| 1x1 con defensa pedagógica | jgbasket | 01:44 | https://www.youtube.com/watch?v=W5eb5q2VRAM |
| Juego de pies, pivote defensivo | jgbasket | 00:17 | https://www.youtube.com/watch?v=Hw8uy1eqMb8 |
| Reacción y desplazamiento defensivo | Ejercicios Baloncesto | 01:49 | https://www.youtube.com/watch?v=KBhcdp_3un8 |
| Circuito de fundamentos | JGBASKET | 07:24 | https://vimeo.com/6369448 |
| Cuatro esquinas, pase, rebote y finalización | jgbasket | 00:20 | https://www.youtube.com/watch?v=w5pi0yPbemo |

Las referencias no suponen vínculo, licencia de redistribución ni aval de sus autores a esta app. No copiar automáticamente su carga, materiales o técnicas sin adecuación.

## 11. Apariencia optimizada para Streamlit

Nueva interfaz visual con un encabezado de identidad, colores azul petróleo/verde, tarjetas de navegación con íconos, controles compactos y ancho de hasta 1400 px para la app embebida. Menú nativo de Streamlit horizontal, sin barra lateral. En móvil, los seis accesos forman dos filas de tres; etapa, momento y material permanecen visibles juntos, sin desborde horizontal.

Las cabeceras repetidas de los módulos interiores ya no se muestran en la app integrada. Los consejos extensos se conservan en desplegables: no se eliminan rutinas, criterios de carga ni advertencias de privacidad. El aviso esencial de dolor/mareo/fatiga y la regla U11 sin extras quedan visibles bajo los selectores. La selección técnica se abre al guardar o al necesitar mostrar un aviso, y las pestañas internas de la biblioteca sincronizan el acceso activo de la navegación exterior sin recargarla.

No cambian las claves `cancha-shooting-v1`, `mi-cancha-jugadores-ui-v1` y `mi-cancha-tecnica-seleccion-v1`. Tampoco cambian validación, porcentaje ponderado, exportación JSON/CSV, perfiles ni los recorridos de cancha. Cualquier formulario no guardado puede perderse al cambiar de programa o material, como antes.

Vista publicada revisada con navegador real; versión nueva probada en Streamlit local (1440 px y móvil 390 px). La publicación del usuario se mantiene intacta hasta que este reemplace los archivos. Instrucciones paso a paso en `ACTUALIZAR_DISENO_STREAMLIT.md`.
