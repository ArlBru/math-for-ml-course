"""Module 1.9: Ax = b, the whole story, checked with NumPy."""
import numpy as np

# 1. Rows and columns: x + y = 3, x - y = 1
A = np.array([[1, 1], [1, -1]])
b = np.array([3, 1])
x = np.linalg.solve(A, b)
print("solution:", x)                                             # [2. 1.]
print("column recipe 2*col1 + 1*col2:", 2 * A[:, 0] + 1 * A[:, 1])   # [3 1]

# 2. Span, basis and rank of the squash matrix
S = np.array([[1, 2], [2, 4]])
print("rank A:", np.linalg.matrix_rank(A), " rank S:", np.linalg.matrix_rank(S))   # 2, 1
print("col2 = 2 * col1:", np.array_equal(S[:, 1], 2 * S[:, 0]))   # True

# 3. Null space and infinitely many solutions
n = np.array([2, -1])
print("S @ (2, -1):", S @ n)                                      # [0 0]
x0 = np.array([3, 0])                                             # one solution of S x = (3, 6)
for t in (0, 1, -2):
    print("  x0 + t*n =", x0 + t * n, "->", S @ (x0 + t * n))     # always [3 6]
print("rank + nullity = columns:", np.linalg.matrix_rank(S), "+", S.shape[1] - np.linalg.matrix_rank(S), "=", S.shape[1])

# 4. Elimination: A3 = L U, staircase solve
A3 = np.array([[1, 2, 1], [2, 5, 3], [1, 3, 3]], dtype=float)
b3 = np.array([4, 10, 7], dtype=float)
L = np.array([[1, 0, 0], [2, 1, 0], [1, 1, 1]], dtype=float)
U = np.array([[1, 2, 1], [0, 1, 1], [0, 0, 1]], dtype=float)
print("L @ U == A3:", np.allclose(L @ U, A3))                     # True
print("pivots:", np.diag(U), " rank:", np.linalg.matrix_rank(A3)) # [1 1 1], 3
print("solution:", np.linalg.solve(A3, b3))                       # [1. 1. 1.]

# 5. Least squares: best line through (0, 6), (1, 0), (2, 0)
t = np.array([0, 1, 2]); y = np.array([6, 0, 0])
X = np.c_[np.ones(3), t]
coef = np.linalg.solve(X.T @ X, X.T @ y)
print("normal equations:", X.T @ X, X.T @ y, "->", coef)           # [5. -3.]
print("lstsq agrees:", np.linalg.lstsq(X, y, rcond=None)[0])
p = X @ coef; e = y - p
print("projection:", p, " error:", e, " error . columns:", X.T @ e)   # [5 2 -1], [1 -2 1], [0 0]

# 6. Eigenbasis: A = P D P^-1, and the shear with one eigenvector
E = np.array([[2, 1], [1, 2]])
vals, P = np.linalg.eigh(E)
D = np.diag(vals)
print("eigenvalues:", vals, " P D P^-1 == E:", np.allclose(P @ D @ np.linalg.inv(P), E))
print("E^10 via D^10:", (P @ np.diag(vals ** 10) @ np.linalg.inv(P)).round())
shear = np.array([[1, 1], [0, 1]])
print("shear eigenvalues:", np.linalg.eigvals(shear).real, " rank of (shear - I):", np.linalg.matrix_rank(shear - np.eye(2)))   # 1 eigen-direction

# 7. PageRank on three pages: A -> B, C ; B -> C ; C -> A
M = np.array([[0, 0, 1], [0.5, 0, 0], [0.5, 1, 0]])
r = np.ones(3) / 3
for _ in range(50):
    r = M @ r
print("PageRank after 50 clicks:", r.round(3))                    # [0.4 0.2 0.4]
w, V = np.linalg.eig(M)
v1 = np.real(V[:, np.argmin(abs(w - 1))]); v1 /= v1.sum()
print("eigenvector for eigenvalue 1:", v1.round(3))

# 8. Four subspaces from the SVD of S
Us, s, Vt = np.linalg.svd(S)
print("singular values:", s.round(3))
print("column space basis:", Us[:, 0].round(3), " left null space:", Us[:, 1].round(3))
print("row space basis:", Vt[0].round(3), " null space:", Vt[1].round(3))
