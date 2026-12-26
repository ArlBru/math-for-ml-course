import numpy as np
np.set_printoptions(suppress=True, precision=3)
A = np.array([[3.0, 0.0], [4.0, 5.0]])

U, s, Vt = np.linalg.svd(A)
print("singular values:", s.round(3))
print("U:\n", U.round(3))
print("V transpose:\n", Vt.round(3))
print("U @ diag(s) @ Vt == A:", np.allclose(U @ np.diag(s) @ Vt, A))

AtA = A.T @ A
print("A^T A:", AtA.tolist(), "| eigenvalues:", np.linalg.eigvalsh(AtA)[::-1].round(3).tolist())
print("square roots:", np.sqrt(np.linalg.eigvalsh(AtA)[::-1]).round(3).tolist())
print("U and V orthogonal:", np.allclose(U.T @ U, np.eye(2)), np.allclose(Vt @ Vt.T, np.eye(2)))
print("product of singular values:", round(s.prod(), 3), "| |det A|:", round(abs(np.linalg.det(A)), 3))
print("sum of squares:", round((s**2).sum(), 3), "| sum of entries squared:", (A**2).sum())

A1 = s[0] * np.outer(U[:, 0], Vt[0])
print("rank-1 approximation:", A1.round(3).tolist())
print("share kept by the first singular value:", round(s[0]**2 / (s**2).sum(), 3))
print("error squared:", round(((A - A1)**2).sum(), 3), "= second singular value squared:", round(s[1]**2, 3))

B = np.array([[1.0, 2.0], [2.0, 4.0]])
sb = np.linalg.svd(B, compute_uv=False)
print("B singular values:", sb.round(3).tolist(), "| rank:", np.linalg.matrix_rank(B))

# a 40 x 40 test image (a ring, a diagonal stripe and a square), then keep only the top k singular values
y, x = np.mgrid[-1:1:40j, -1:1:40j]
r = np.sqrt((x - 0.15) ** 2 + (y + 0.1) ** 2)
img = (np.exp(-((r - 0.55) ** 2) / 0.01) + 0.8 * np.exp(-(((x + y) * 0.7) ** 2) / 0.02)
       + 0.5 * ((np.abs(x - 0.45) < 0.15) & (np.abs(y + 0.5) < 0.15)))
si = np.linalg.svd(img, compute_uv=False)
for k in (1, 5, 10, 20):
    print(f"image: top {k:>2} of 40 singular values keep {100 * (si[:k]**2).sum() / (si**2).sum():.1f}% of the energy")
