# Actualizar tu app: rutina en tabla y cancha de referencia

App existente: https://jugadoresbasqeutlaescuelita.streamlit.app/

**Este paquete está preparado y probado localmente. No se modificó tu publicación ni tu repositorio desde esta conversación.**

## Antes de actualizar

1. Abrí la app actual en el navegador donde tenés tus registros.
2. En el registro de lanzamientos, buscá Respaldo y traslado a otro dispositivo y descargá el **JSON completo**. Podés llegar desde Planilla de cancha → Registrar lanzamientos. En U15/U17 y mayores también desde Alto rendimiento.
3. Guardá una copia de los archivos actuales del repositorio o identificá su último commit, por si querés volver atrás.

## Reemplazar los archivos en el mismo repositorio

1. Descargá y **descomprimí** `Mi_Cancha_Jugadores_Streamlit_Tabla.zip`.
2. Abrí el repositorio que ya está conectado a esta app de Streamlit. No crees una app nueva ni cambies la dirección publicada.
3. Subí los archivos descomprimidos a la misma carpeta que usás como raíz del proyecto, reemplazando los anteriores. **No subas el ZIP como único archivo.** No dejes otra carpeta extra entre la raíz y `app.py` si antes estaba en la raíz.
4. Comprobá especialmente estos archivos:
   - `app.py`: cambia la navegación de Streamlit a una franja superior, sin barra lateral.
   - `assets/jugadores.html`: contiene el nuevo diseño, la biblioteca, los videos y la planilla.
   - `.streamlit/config.toml`: aplica los colores del nuevo tema. La carpeta empieza con punto; algunos exploradores la ocultan. Activá Ver archivos ocultos si no aparece.
   - `README.md`, `ACTUALIZAR_DISENO_STREAMLIT.md`, `PRUEBAS.txt`, `tests/`, `recursos/` y demás archivos del paquete: mantener la distribución completa.
5. Confirmá los cambios con **Commit changes** en la rama que usa Streamlit. No cambies el nombre ni la ubicación del archivo de entrada si tu configuración apunta a ese mismo `app.py`.
6. Streamlit normalmente vuelve a ejecutar la app después de actualizar el código. Esperá a que termine. Si no aparece el nuevo tema, usá Reboot app desde la administración de tu app.
7. Recargá el navegador. En computadora podés usar Ctrl+F5 o Cmd+Shift+R para descartar una copia visual anterior.

## Cómo reconocer la nueva versión

- Planilla de cancha: tabla con P., Zona, Plan, I, C y %; sin metros.
- Tocá un número de la cancha para ir a su fila.
- Un solo botón Guardar tabla; borradores locales pendientes claramente identificados.
- No es necesario cargar cada serie con un formulario.


- Encabezado: **Una práctica. Una mejora.**
- Menú superior: Mi entrenamiento / Recursos / Compartir - QR.
- Sin barra lateral ocupando ancho.
- Seis accesos con íconos: Formación, Ejercicios por técnica, Videos, Alto rendimiento, Planilla de cancha y Mis porcentajes.
- En celular, accesos en dos filas de tres y los selectores de etapa, momento y material en una misma fila.
- Un solo encabezado de identidad. Consejos extensos en desplegables; cuidados esenciales visibles.
- La sección Compartir / QR ya propone tu URL pública. Revisá siempre el recorrido generado antes de imprimir el QR.

## Registros y pruebas después del cambio

Se mantiene la clave del historial y se leen respaldos JSON v1 y v2. Los nuevos respaldos son v2 y requieren esta versión para restaurarse. Las sesiones antiguas se conservan, solo lectura en la tabla y editables como series en el historial. Los registros nuevos sin medida no inventan metros. La actualización no agrega cuentas, nube ni sincronización. Mantener el mismo dominio/navegador ayuda a conservar el historial, pero no reemplaza el respaldo: el navegador puede borrar o bloquear almacenamiento.

1. Comprobá tus registros en el navegador habitual. Si faltan, importá tu JSON desde el registro.
2. Probá la vista en computadora y teléfono: etapa, material, ejercicios, videos, planilla, completar I y C en la tabla, Guardar tabla y exportar JSON.
3. Una ventana privada sirve para comprobar el diseño y acceso público, **no** para comprobar el historial de tu navegador normal.
4. Nunca subas tu JSON personal ni un Excel completado al repositorio público.

La carpeta `docs/` actualiza también la distribución instalable opcional (`Mi_Cancha_Jugadores_Web_Instalable_Tabla.zip`). Streamlit sigue necesitando internet; las fichas del HTML descargado funcionan offline y los videos externos requieren conexión. Para esta actualización no necesitás cambiar de plataforma. Los ZIP anteriores de la versión visual quedan desactualizados: usar los dos ZIP con sufijo `_Tabla`.
