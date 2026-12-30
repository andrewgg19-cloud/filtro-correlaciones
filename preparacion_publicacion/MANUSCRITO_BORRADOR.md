# El filtro también puede crear correlaciones: un ejemplo reproducible de selección por la suma

**Andrés Germán García** · Investigador independiente

**Estado:** borrador editorial para revisión. Este documento delimita el ejemplo existente sin sustituir los archivos originales.

## Resumen

Una regla de selección puede modificar la asociación observada entre variables. Se examina un ejemplo en el que dos variables normales estándar independientes se retienen solo cuando su suma supera un umbral. Una derivación muestra que la covarianza condicional en este caso es negativa, y una simulación con semilla fija ilustra el efecto. El ejemplo no afirma que toda selección no factorizable produzca covarianza no nula ni que una correlación observada establezca causalidad. El fenómeno se considera en relación con el sesgo de selección y el trabajo de Berkson.

**Palabras clave:** selección; correlación; covarianza; sesgo del colisionador; reproducibilidad.

## 1. Modelo

Sean X e Y independientes, ambas con distribución normal estándar. Se retienen observaciones que satisfacen S=X+Y>1. Definimos también D=X−Y. Por normalidad conjunta, S y D son independientes y ambas siguen N(0,2). Las expresiones X=(S+D)/2 e Y=(S−D)/2 se mantienen tras seleccionar por S.

## 2. Covarianza condicionada

Como la selección depende únicamente de S, D sigue siendo independiente de S bajo la condición S>1, con media 0 y varianza 2. Por tanto:

\[
\operatorname{Cov}(X,Y\mid S>1)=\frac{\operatorname{Var}(S\mid S>1)-2}{4}. \tag{1}
\]

Sea a=1/√2 y λ=φ(a)/[1−Φ(a)], con φ y Φ la densidad y la distribución acumulada de la normal estándar. La fórmula de la normal truncada da:

\[
\operatorname{Var}(S\mid S>1)=2\,[1+a\lambda-\lambda^2], \tag{2}
\]

por lo que:

\[
\operatorname{Cov}(X,Y\mid S>1)=\frac{\lambda(a-\lambda)}{2}<0. \tag{3}
\]

La desigualdad sigue de λ=E[Z|Z>a]>a para Z normal estándar. Así, la covarianza, inicialmente nula, se vuelve negativa en este ejemplo concreto.

## 3. Simulación reproducible

La copia `simulation_corregida.py` genera 5,000 parejas normales independientes con semilla 42, aplica el filtro X+Y>1 y calcula covarianza y correlación muestrales antes y después. La gráfica distingue las observaciones retenidas de las excluidas. Las cantidades simuladas son estimaciones que fluctúan con la semilla y el tamaño muestral; el resultado analítico de la sección anterior no depende de una semilla.

## 4. Alcance

El ejemplo muestra que una regla conjunta de selección **puede** inducir asociación. No toda selección conjunta produce covarianza no nula: la dependencia estadística y la covarianza son conceptos diferentes. Además, observar que la selección depende de una variable no basta, por sí solo, para concluir que induce una correlación entre dos variables. La interpretación causal necesita un diseño y supuestos adicionales.

## 5. Referencias iniciales

- Berkson, J. (1946). Limitations of the application of fourfold table analysis to hospital data. *Biometrics Bulletin*, 2(3), 47–53. Verificar los metadatos completos antes del envío.
- Pearl, J. (2000). *Causality: Models, Reasoning, and Inference*. Cambridge University Press. Verificar edición y datos bibliográficos antes del envío.

## Disponibilidad

La copia corregida y la nota de revisión se encuentran en `preparacion_publicacion/`. El manuscrito y la simulación originales permanecen en sus rutas del repositorio. Deben completarse la revisión de la derivación, las referencias y las instrucciones editoriales del destino antes de enviar.
