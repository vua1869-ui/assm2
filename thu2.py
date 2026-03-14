import numpy as np
X = np.array([0, 1, 2, 3, 4])
P = np.array([0.40, 0.35, 0.15, 0.08, 0.02])
E_X = np.sum(X * P)
E_X2 = np.sum((X ** 2) * P)
Var_X = E_X2 - E_X**2
Std_X = np.sqrt(Var_X)

print(f"Kỳ vọng E(X) = {E_X:.2f}")
print(f"Phương sai Var(X) = {Var_X:.3f}")
print(f"Độ lệch chuẩn σ = {Std_X:.3f}")
