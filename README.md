# Comparación de soluciones analíticas y numéricas

**Autor:** Nathan Hamed Rivera  
**Universidad:** Hybridge  
**Carrera:** Ingeniería en Inteligencia Artificial

## Objetivo

Comparar la solución exacta de una ecuación diferencial separable con la aproximación numérica obtenida mediante el método de Euler.

## 1. Planteamiento del problema

Se seleccionó la siguiente ecuación diferencial:

$$\frac{dy}{dt}=y$$

Condiciones iniciales:

- y(0) = 1
- Intervalo: [0, 1]
- Tamaño del paso: h = 0.2

## 2. Solución analítica

Aplicamos el método de separación de variables:

$$\frac{dy}{y}=dt$$

Integramos ambos lados:

$$\ln|y|=t+C$$

Despejamos:

$$y=Ce^t$$

Aplicando la condición inicial y(0) = 1, obtenemos C = 1.

Por lo tanto, la solución exacta es:

$$y(t)=e^t$$

## 3. Método de Euler

La fórmula general del método de Euler es:

$$y_{n+1}=y_n+h f(t_n,y_n)$$

Para nuestra ecuación:

$$y_{n+1}=y_n+0.2y_n$$

Se realizan cinco iteraciones para cubrir el intervalo establecido.

## 4. Resultados

| Tiempo | Solución exacta | Euler | Error absoluto |
|---|---|---|---|
| 0.0 | 1.000000 | 1.000000 | 0.000000 |
| 0.2 | 1.221403 | 1.200000 | 0.021403 |
| 0.4 | 1.491825 | 1.440000 | 0.051825 |
| 0.6 | 1.822119 | 1.728000 | 0.094119 |
| 0.8 | 2.225541 | 2.073600 | 0.151941 |
| 1.0 | 2.718282 | 2.488320 | 0.229962 |

## 5. Gráfica comparativa

![Comparación de soluciones](comparacion.png)

## 6. Instalación y ejecución

Instalar las dependencias:

```bash
pip install -r requirements.txt
```

Ejecutar el programa:

```bash
python main.py
```

## 7. Conclusión

El método de Euler permite aproximar la solución de una ecuación diferencial mediante operaciones sencillas. Sin embargo, se observa que el error aumenta conforme avanzan las iteraciones.

Para obtener una aproximación más precisa, se puede reducir el tamaño del paso. Esta actividad permite comprender las diferencias entre los métodos analíticos y numéricos, así como sus ventajas y limitaciones.
