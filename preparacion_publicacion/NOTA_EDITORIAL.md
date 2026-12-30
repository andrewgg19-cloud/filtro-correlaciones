# Filtro y correlaciones: preparación editorial

**Autor:** Andrés Germán García.

Esta carpeta propone una copia corregida de la simulación sin modificar los originales. La copia extrae el elemento [0,1] de las matrices de covarianza y correlación antes de formatearlo; guarda la gráfica en lugar de requerir una ventana interactiva. Ejecutar `python preparacion_publicacion/simulation_corregida.py` desde la raíz. Requiere NumPy y Matplotlib.

El README original menciona `simulacion.py`, mientras que el archivo existente se llama `simulation.py`. El script original intenta formatear matrices completas con `.4f` y se detiene. Se mantienen ambos archivos originales.

## Alcance matemático a revisar

El README afirma que una región no factorizable induce inevitablemente covarianza distinta de cero. El manuscrito `paper.tex` expresa una conclusión existencial, aunque su razonamiento general debe precisarse. La no factorización no garantiza por sí sola covarianza no nula: bajo variables independientes simétricas, una selección conjunta invariante ante el cambio de signo individual puede producir dependencia con covarianza cero. Asimismo, I(R;F)>0 no implica por sí sola correlación entre dos componentes de R. El ejemplo concreto de selección por la suma debe analizarse bajo las hipótesis declaradas.

## Pendientes

Revisar la proposición y demostrar el ejemplo concreto; distinguir dependencia, covarianza y causalidad; contrastar con Berkson y la literatura pertinente; comprobar figuras y textos bilingües; fijar versión y conciliar el nombre del script. No se modifica el trabajo original ni se afirman resultados de validación general.

Base consultada: `filtro-correlaciones`, commit `b15c952215ba2b50cd4a958332356a96c38760af`.
