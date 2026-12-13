import numpy as np
A  = np.array([[1, 3], [2, -1]])        # e1 -> (1,2), e2 -> (3,-1)
v  = np.array([2, 1])
print("Av            :", A @ v)                              # the recipe
print("column view   :", 2 * A[:, 0] + 1 * A[:, 1])          # 2*col1 + 1*col2
print("row view      :", [int(A[0] @ v), int(A[1] @ v)])     # dot products (Module 1.2)

R = np.array([[0, -1], [1, 0]])          # rotate 90 degrees
S = np.array([[1, 1], [0, 1]])           # shear
print("R @ (3,1)     :", R @ np.array([3, 1]),
      "| length kept:", np.linalg.norm([3, 1]).round(3), np.linalg.norm(R @ [3, 1]).round(3))
print("RS (shear, then rotate):\n", R @ S)
print("SR (rotate, then shear):\n", S @ R)

for name, M in [("stretch", np.diag([2, 3])), ("shear", S), ("rotate", R), ("squash", np.array([[1, 2], [2, 4]]))]:
    print(f"det {name:8s}:", round(np.linalg.det(M), 3))

W = np.array([[1, 0], [0, 1], [1, 1]]); x = np.array([2, -1]); b = np.array([0, 0, 1])
print("dense layer Wx + b:", W @ x + b, "| shape", W.shape, "x", x.shape, "->", (W @ x + b).shape)
