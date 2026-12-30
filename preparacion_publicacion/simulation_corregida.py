import numpy as np
import matplotlib.pyplot as plt

# 1. Reproducibility configuration
np.random.seed(42)
n_samples = 5000

# 2. Independent variables generation
X = np.random.normal(0, 1, n_samples)
Y = np.random.normal(0, 1, n_samples)

# 3. Selection filter application
# Condition: sum of X and Y must be greater than 1.0
c_threshold = 1.0
mask = (X + Y) > c_threshold

X_filtered = X[mask]
Y_filtered = Y[mask]

# 4. Covariances and correlations calculation
cov_orig = np.cov(X, Y)[0, 1]
corr_orig = np.corrcoef(X, Y)[0, 1]

cov_filt = np.cov(X_filtered, Y_filtered)[0, 1]
corr_filt = np.corrcoef(X_filtered, Y_filtered)[0, 1]

# 5. Visualization
plt.figure(figsize=(10, 6))

# Discarded data (don't meet the condition)
plt.scatter(X[~mask], Y[~mask], color='lightgray', alpha=0.5, label='Discarded by filter')

# Selected data
plt.scatter(X_filtered, Y_filtered, color='#1f77b4', alpha=0.6, label='Selected (X + Y > 1)')

# Threshold line
x_line = np.linspace(-3, 3, 100)
y_line = c_threshold - x_line
plt.plot(x_line, y_line, color='red', linestyle='--', linewidth=2, label='Selection boundary ($X + Y = 1$)')

# Annotations
text_stats = (
    f"Before filter:\n"
    f"  Covariance = {cov_orig:.4f}\n"
    f"  Correlation = {corr_orig:.4f}\n\n"
    f"After filter:\n"
    f"  Covariance = {cov_filt:.4f}\n"
    f"  Correlation = {corr_filt:.4f}"
)
plt.text(-3.2, -1.5, text_stats, fontsize=10, bbox=dict(facecolor='white', alpha=0.8, edgecolor='gray'))

# Styling
plt.title('Correlation Induced by Selection Bias (Collider)', fontsize=14, fontweight='bold')
plt.xlabel('$X$', fontsize=12)
plt.ylabel('$Y$', fontsize=12)
plt.xlim(-3.5, 3.5)
plt.ylim(-3.5, 3.5)
plt.axhline(0, color='black', linewidth=0.5, alpha=0.5)
plt.axvline(0, color='black', linewidth=0.5, alpha=0.5)
plt.legend(loc='upper right', frameon=True, shadow=True)
plt.grid(True, linestyle=':', alpha=0.6)

plt.tight_layout()
plt.savefig('seleccion_correlaciones.png', dpi=180)
plt.close()



