"""Module 1.8: determinants, rank and dimensionality reduction, checked with NumPy."""
import numpy as np

A = np.array([[3, 1], [1, 2]])
B = np.array([[2, 0], [0, 1]])
S = np.array([[1, 2], [2, 4]])

# 1. Determinant = area of the unit square after A
print("det A:", round(np.linalg.det(A), 6))                     # 5
corners = A @ np.array([[0, 1, 1, 0], [0, 0, 1, 1]])
x, y = corners
shoelace = 0.5 * abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))
print("parallelogram area:", shoelace)                            # 5.0
print("det with columns swapped:", round(np.linalg.det(A[:, ::-1]), 6))   # -5, a flip

# 2. Products and inverses
print("det AB:", round(np.linalg.det(A @ B), 6), "det BA:", round(np.linalg.det(B @ A), 6))   # 10, 10
print("det A^-1:", round(np.linalg.det(np.linalg.inv(A)), 6))     # 0.2

# 3. Singular and rank
print("det S:", round(np.linalg.det(S), 6), "rank S:", np.linalg.matrix_rank(S))   # 0, 1
M3 = np.array([[1, 0, 1], [0, 1, 1], [1, 1, 2]])
print("3x3 det:", round(np.linalg.det(M3), 6), "rank:", np.linalg.matrix_rank(M3))   # 0, 2
print("singular values of S:", np.linalg.svd(S, compute_uv=False).round(3))   # [5. 0.]

# 4. Covariance of a tiny centred dataset
X = np.array([[-3, -2], [-1, 0], [0, 0], [1, 2], [3, 0]], dtype=float)
print("column means:", X.mean(axis=0))                            # [0. 0.]
C = np.cov(X, rowvar=False)
print("covariance:\n", C)                                         # [[5 2] [2 2]]
print("same as X^T X / (n-1):", np.allclose(C, X.T @ X / (len(X) - 1)))
vals, vecs = np.linalg.eigh(C)
print("eigenvalues:", vals.round(6))                              # [1. 6.]
print("top eigenvector:", vecs[:, -1].round(3))                   # +/- [0.894 0.447] = (2, 1)/sqrt(5)
print("det C:", round(np.linalg.det(C), 6), "= product of eigenvalues:", round(vals.prod(), 6))   # 6

# 5. PCA: keep one direction
share = vals[-1] / vals.sum()
print("variance kept by one component:", round(share, 4))        # 0.8571 = 6/7
z = X @ vecs[:, -1]                                               # 1D coordinates
print("1D scores:", z.round(3))
print("variance of the scores:", round(z.var(ddof=1), 6))         # 6.0

# 6. Nearly duplicate features -> nearly singular covariance
rng = np.random.default_rng(0)
f1 = rng.normal(size=200)
f2 = f1 + 0.01 * rng.normal(size=200)                             # almost a copy
C2 = np.cov(np.c_[f1, f2], rowvar=False)
print("near-copy eigenvalues:", np.linalg.eigvalsh(C2).round(5), "det:", f"{np.linalg.det(C2):.2e}")
