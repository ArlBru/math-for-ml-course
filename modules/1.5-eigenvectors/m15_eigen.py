import numpy as np
A = np.array([[2, 1], [1, 2]])
print("A @ (1, 1)  :", A @ [1, 1], " -> 3 x (1, 1)")
print("A @ (1, -1) :", A @ [1, -1], " -> 1 x (1, -1)")
print("A @ (1, 0)  :", A @ [1, 0], " -> turned, not an eigenvector")
vals, vecs = np.linalg.eigh(A); vals, vecs = vals[::-1], vecs[:, ::-1]
print("eigenvalues :", np.round(vals, 3))
print("eigenvectors (columns, unit length):\n", np.round(vecs, 3))
print("trace", np.trace(A), "= sum", round(vals.sum(), 3), "| det", round(np.linalg.det(A), 3), "= product", round(vals.prod(), 3))

B = np.array([[4, 1], [2, 3]])
print("B eigenvalues:", np.round(np.sort(np.linalg.eigvals(B).real)[::-1], 3), "| B @ (1,1):", B @ [1, 1], "| B @ (1,-2):", B @ [1, -2])

R = np.array([[0, -1], [1, 0]])
print("rotation eigenvalues:", np.linalg.eig(R)[0])

v = np.array([1.0, 0.0])                       # power iteration
for k in range(1, 6):
    v = A @ v
    print(f"A^{k} (1,0) = {v.astype(int)}  direction {np.round(v / np.linalg.norm(v), 3)}")
print("PC1 share of variance:", 3 / (3 + 1))
