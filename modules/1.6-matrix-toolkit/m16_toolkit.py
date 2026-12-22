import numpy as np
np.set_printoptions(suppress=True)
I = np.eye(2, dtype=int)
A = np.array([[2, 1], [1, 2]])
M = np.array([[3, 1], [2, 1]])

print("I @ M:", (I @ M).tolist(), "| M @ I:", (M @ I).tolist())
print("A - 3I:", (A - 3 * I).tolist())

print("M transpose:", M.T.tolist(), "| (M^T)^T == M:", np.array_equal(M.T.T, M))
print("A symmetric:", np.array_equal(A, A.T), "| M symmetric:", np.array_equal(M, M.T))
print("(AM)^T == M^T A^T:", np.array_equal((A @ M).T, M.T @ A.T))

x = np.array([[1], [2]]); y = np.array([[3], [4]])
print("x^T y (1x1):", (x.T @ y).tolist(), "| x y^T (2x2):", (x @ y.T).tolist())

Minv = np.linalg.inv(M)
print("det M:", round(np.linalg.det(M), 3), "| M inverse:", np.round(Minv).astype(int).tolist())
print("M @ M_inv:", np.round(M @ Minv).astype(int).tolist())
print("M @ (1,1):", (M @ [1, 1]).tolist(), "| M_inv @ (4,3):", np.round(Minv @ [4, 3]).astype(int).tolist())

B = np.array([[4, 1], [2, 3]])
print("det B:", round(np.linalg.det(B), 3), "| B inverse x 10:", np.round(10 * np.linalg.inv(B)).astype(int).tolist())
print("B @ B_inv:", (np.round(B @ np.linalg.inv(B), 10) + 0.0).tolist())

S = np.array([[1, 2], [2, 4]])
print("det S:", round(np.linalg.det(S), 3), "| S @ (2,-1):", (S @ [2, -1]).tolist(), "| S @ (0,0):", (S @ [0, 0]).tolist())

Q = np.array([[0.6, -0.8], [0.8, 0.6]])
print("Q^T Q:", np.round(Q.T @ Q, 10).tolist(), "| det Q:", round(np.linalg.det(Q), 3))
v = Q @ [3, 4]
print("Q @ (3,4):", np.round(v, 3).tolist(), "| length:", round(np.linalg.norm(v), 3))
print("Q inverse == Q^T:", np.allclose(np.linalg.inv(Q), Q.T))
F = np.array([[1, 0], [0, -1]])
print("reflection det:", round(np.linalg.det(F), 3))

X = np.array([[1, 1], [1, 2], [1, 3]]); yv = np.array([1, 2, 2])
XtX = X.T @ X; Xty = X.T @ yv
print("X^T X:", XtX.tolist(), "| X^T y:", Xty.tolist(), "| det:", round(np.linalg.det(XtX), 3))
w = np.linalg.solve(XtX, Xty)
print("weights (intercept, slope):", np.round(w, 3).tolist(), "| lstsq agrees:", np.allclose(w, np.linalg.lstsq(X, yv, rcond=None)[0]))
print("det(MB) = det M * det B:", round(np.linalg.det(M @ B), 3), "=", round(np.linalg.det(M) * np.linalg.det(B), 3))
