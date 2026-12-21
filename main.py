import numpy as np
import matplotlib.pyplot as plt

# Parámetros iniciales
h = 0.2
t = np.linspace(0, 1, 6)
y0 = 1

# Solución analítica: y(t) = e^t
y_exacta = np.exp(t)

# Método de Euler
y_euler = np.zeros(len(t))
y_euler[0] = y0

for i in range(1, len(t)):
    y_euler[i] = y_euler[i - 1] + h * y_euler[i - 1]

# Cálculo del error absoluto
error = np.abs(y_exacta - y_euler)

# Tabla de resultados
print("Comparación de soluciones")
print("-" * 55)
print("t\tExacta\t\tEuler\t\tError")

for i in range(len(t)):
    print(f"{t[i]:.1f}\t{y_exacta[i]:.6f}\t{y_euler[i]:.6f}\t{error[i]:.6f}")

# Gráfica comparativa
plt.figure(figsize=(10, 6))

plt.plot(t, y_exacta, 'b-o', label='Solución analítica')
plt.plot(t, y_euler, 'r--s', label='Método de Euler')

plt.title('Comparación de soluciones analíticas y numéricas')
plt.xlabel('Tiempo (t)')
plt.ylabel('y(t)')
plt.legend()
plt.grid(True)

plt.figtext(0.5, 0.02, 'Nathan Hamed Rivera',
            ha='center', alpha=0.6)

plt.savefig('comparacion.png', dpi=300)
plt.show()