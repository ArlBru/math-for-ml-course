"""Module 1.10 — One matrix, every lens. Checks all nine stations on A = [[2, 1], [1, 2]]."""
import numpy as np

A = np.array([[2, 1], [1, 2]])
c1, c2 = A[:, 0], A[:, 1]

print("1  vectors (columns):", c1, c2)
print("2  dot product of the columns:", c1 @ c2)
print("3  norm of each column:", np.linalg.norm(c1).round(3), "= sqrt(5):", np.isclose(np.linalg.norm(c1), 5 ** 0.5))
print("4  basis arrows land on the columns:", A @ [1, 0], A @ [0, 1])

vals, vecs = np.linalg.eigh(A)
print("5  eigenvalues:", vals, " A(1, 1) =", A @ [1, 1], " A(1, -1) =", A @ [1, -1])
print("6  symmetric:", np.array_equal(A, A.T), " inverse:", np.linalg.inv(A).round(3).tolist(),
      " eigenvectors perpendicular:", np.isclose(vecs[:, 0] @ vecs[:, 1], 0))

U, S, Vt = np.linalg.svd(A)
print("7  singular values:", S, " U S V^T == A:", np.allclose(U @ np.diag(S) @ Vt, A))
print("8  determinant:", round(np.linalg.det(A), 6), " rank:", np.linalg.matrix_rank(A),
      " = product of eigenvalues:", vals.prod())
print("   as a covariance, variance kept by the top component:", vals.max() / vals.sum())

x = np.linalg.solve(A, [3, 3])
print("9  solve A x = (3, 3):", x, " null space dimension:", A.shape[1] - np.linalg.matrix_rank(A))
