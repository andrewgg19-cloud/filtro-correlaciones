import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)
n_samples = 5000

X = np.random.normal(0, 1, n_samples)
Y = np.random.normal(0, 1, n_samples)

mask = (X + Y) > 1.0
X_filtered, Y_filtered = X[mask], Y[mask]

plt.figure(figsize=(10, 6))
plt.scatter(X[~mask], Y[~mask], color='lightgray', alpha=0.5, label='Descartados')
plt.scatter(X_filtered, Y_filtered, color='#1f77b4', alpha=0.6, label='Seleccionados')
plt.plot(np.linspace(-3,3,100), 1.0 - np.linspace(-3,3,100), color='red', linestyle='--', label='Límite ($X+Y=1$)')

plt.title('Inducción de Correlación por Sesgo de Selección', fontsize=14, fontweight='bold')
plt.xlabel('$X$')
plt.ylabel('$Y$')
plt.xlim(-3.5, 3.5); plt.ylim(-3.5, 3.5)
plt.legend()
plt.grid(True, linestyle=':', alpha=0.6)
plt.tight_layout()
plt.show()
