# Module 1.6 — The matrix toolkit: do nothing, flip, undo

Four matrices that turn up everywhere in ML: the identity that changes nothing, the transpose that swaps rows and columns, the inverse that undoes, and the orthogonal matrices that move space without bending it. SVD (Module 1.7) is written entirely in this vocabulary.

| Field | Value |
| --- | --- |
| Spine position | Block 1, Linear algebra · Module 1.6 of 35 |
| Builds on | 1.4 Matrices as machines, determinants · 1.5 the identity in det(A − λI) |
| Sets up | 1.7 SVD (A = UΣVᵀ), least squares, the Wᵀ in backpropagation |
| Hook | Do nothing, flip, undo. |
| Code | [m16_toolkit.py](m16_toolkit.py) checks every exercise |
| Explainer video | [Watch (5 min 17 s)](https://d2ol7oe51mr4n9.cloudfront.net/user_3EolX9F2UAt6xgoU7HbryvfmBGS/c1cc69aa-7875-4a94-ad45-c6fce086d6dd.mp4) |

## Learning goals

1. Say what the identity matrix I does and why A − λI subtracts λ from the diagonal only.
2. Transpose a matrix, spot a symmetric one, and write a dot product as xᵀy.
3. Invert a 2×2 matrix, check the result with AA⁻¹ = I, and explain why det = 0 means no inverse.
4. Recognise an orthogonal matrix from QᵀQ = I, and say why it keeps every length and angle.
5. Solve a small least-squares fit with the normal equation (XᵀX)⁻¹Xᵀy.

## Definitions

A is an m×n matrix; square matrices are n×n.

| Term | Definition |
| --- | --- |
| Identity matrix I | The square matrix with 1s on the diagonal and 0s elsewhere. IA = AI = A for every A of matching size. |
| Transpose Aᵀ | The matrix whose rows are the columns of A: (Aᵀ)ᵢⱼ = Aⱼᵢ. An m×n matrix becomes n×m. |
| Symmetric matrix | A square matrix equal to its own transpose: A = Aᵀ. |
| Inverse A⁻¹ | For a square A, the matrix with AA⁻¹ = A⁻¹A = I. |
| Invertible (non-singular) | A square matrix that has an inverse. This happens exactly when det A ≠ 0. |
| Singular | A square matrix with det A = 0. It has no inverse. |
| Orthogonal matrix Q | A square matrix with QᵀQ = I. Its columns are unit vectors at right angles, Q⁻¹ = Qᵀ, and det Q = 1 (a rotation) or −1 (a reflection). |
| Determinant (recap of 1.4) | The factor by which A scales areas (volumes in 3D). Its sign says whether orientation flips. |

Three rules to keep: (AB)ᵀ = BᵀAᵀ, (AB)⁻¹ = B⁻¹A⁻¹ (both reverse the order), and det(AB) = det A × det B.

## The lesson

**The identity: the matrix that does nothing.** I has 1s on the diagonal and 0s elsewhere. Every arrow comes out exactly as it went in, so IA = AI = A, just as 1 × 5 = 5. You already used it in 1.5: A − λI subtracts λ from the diagonal only, because λI is λ on the diagonal and zero everywhere else.

$$A - 3I = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix} - \begin{pmatrix} 3 & 0 \\ 0 & 3 \end{pmatrix} = \begin{pmatrix} -1 & 1 \\ 1 & -1 \end{pmatrix}$$

**The transpose: rows become columns.** Write the first row as the first column, the second row as the second column: a mirror along the diagonal. A 3×2 data table X becomes a 2×3 table Xᵀ. A matrix equal to its own transpose is symmetric, like A = [[2, 1], [1, 2]] from 1.5. Symmetric matrices always have perpendicular eigenvectors, which is why (1, 1) and (1, −1) met at a right angle.

**The dot product is a transpose.** Treat vectors as columns. Then xᵀy is a row times a column: one number, the dot product from 1.2. With x = (1, 2) and y = (3, 4), xᵀy = 3 + 8 = 11. Flip the order and xyᵀ is a whole 2×2 matrix, the outer product.

**The inverse: the undo button.** A⁻¹ sends every arrow back to where it started, so AA⁻¹ = I. For a 2×2 matrix: swap the diagonal, negate the other two entries, divide by the determinant.

$$\begin{pmatrix} a & b \\ c & d \end{pmatrix}^{-1} = \frac{1}{ad - bc}\begin{pmatrix} d & -b \\ -c & a \end{pmatrix}$$

Take M = [[3, 1], [2, 1]]. det M = 1, so M⁻¹ = [[1, −1], [−2, 3]]. M sends (1, 1) to (4, 3); M⁻¹ sends (4, 3) back to (1, 1).

**When there is no undo.** The formula divides by the determinant, so det = 0 means no inverse. Module 1.4 explains why: det = 0 squashes the plane onto a line. S = [[1, 2], [2, 4]] sends both (2, −1) and (0, 0) to (0, 0), so from the output alone there is no way back. Such a matrix is singular.

**Orthogonal matrices: moves that keep their shape.** A rotation or a reflection moves every arrow but keeps every length and angle. The test is QᵀQ = I: the columns are unit vectors at right angles. That gives a free inverse, Q⁻¹ = Qᵀ, and det Q = 1 (rotation) or −1 (reflection). Q = [[0.6, −0.8], [0.8, 0.6]] turns (3, 4) into (−1.4, 4.8), still of length 5.

**Why ML cares.** Least squares, the maths behind linear regression, uses all three tools at once: the normal equation w = (XᵀX)⁻¹Xᵀy. Backpropagation sends errors backwards through a layer with Wᵀ. And SVD writes every matrix as orthogonal × stretch × orthogonal: A = UΣVᵀ.

**Teach it back without notes:** What does I do? What is the transpose of [[3, 1], [2, 1]]? Why does det = 0 mean no inverse? How do you check that a matrix is orthogonal, and what do you get for free when it is?

## Worked exercises

**1. The matrix that does nothing.** M = [[3, 1], [2, 1]]. Compute IM and MI. Then compute A − 3I for A = [[2, 1], [1, 2]].

<details><summary>Solution</summary>

IM = MI = M. A − 3I = [[−1, 1], [1, −1]]: only the diagonal changes. Its determinant is 1 − 1 = 0, which is exactly why λ = 3 was an eigenvalue in 1.5.
</details>

**2. Transpose and symmetry.** Find Mᵀ. Is M symmetric? Is A? What is (Mᵀ)ᵀ?

<details><summary>Solution</summary>

Mᵀ = [[3, 2], [1, 1]]. M is not symmetric. A is: Aᵀ = A. Transposing twice gives M back.
</details>

**3. Dot product as a transpose.** x = (1, 2), y = (3, 4) as columns. Compute xᵀy and xyᵀ. What shape is each?

<details><summary>Solution</summary>

xᵀy = 1×3 + 2×4 = 11, a 1×1 result (a number). xyᵀ = [[3, 4], [6, 8]], a 2×2 matrix.
</details>

**4. Invert and undo.** Find M⁻¹, check MM⁻¹ = I, then use it to undo M(1, 1).

<details><summary>Solution</summary>

det M = 3×1 − 1×2 = 1, so M⁻¹ = [[1, −1], [−2, 3]]. MM⁻¹ = [[3 − 2, −3 + 3], [2 − 2, −2 + 3]] = I. M(1, 1) = (4, 3), and M⁻¹(4, 3) = (4 − 3, −8 + 9) = (1, 1).
</details>

**5. An inverse with fractions.** B = [[4, 1], [2, 3]] from 1.5. Find B⁻¹.

<details><summary>Solution</summary>

det B = 12 − 2 = 10. B⁻¹ = (1/10)[[3, −1], [−2, 4]] = [[0.3, −0.1], [−0.2, 0.4]]. Check one entry: 4×0.3 + 1×(−0.2) = 1.
</details>

**6. No undo.** S = [[1, 2], [2, 4]]. Find det S, then compute S(2, −1) and S(0, 0). Why can S not be inverted?

<details><summary>Solution</summary>

det S = 4 − 4 = 0. S(2, −1) = (0, 0) and S(0, 0) = (0, 0). Two different inputs give the same output, so nothing can tell them apart afterwards. S is singular.
</details>

**7. An orthogonal matrix.** Q = [[0.6, −0.8], [0.8, 0.6]]. Check QᵀQ = I, find det Q, and compute the length of Q(3, 4).

<details><summary>Solution</summary>

QᵀQ = [[0.36 + 0.64, −0.48 + 0.48], [−0.48 + 0.48, 0.64 + 0.36]] = I. det Q = 0.36 + 0.64 = 1, so Q is a rotation. Q(3, 4) = (−1.4, 4.8), and √(1.96 + 23.04) = 5: the same length as (3, 4). Q⁻¹ is simply Qᵀ.
</details>

**8. Least squares with the toolkit.** Fit y = w₀ + w₁x to the points (1, 1), (2, 2), (3, 2). Use X = [[1, 1], [1, 2], [1, 3]] (a column of 1s for the intercept) and w = (XᵀX)⁻¹Xᵀy.

<details><summary>Solution</summary>

XᵀX = [[3, 6], [6, 14]], with det 42 − 36 = 6. Xᵀy = (5, 11). (XᵀX)⁻¹ = (1/6)[[14, −6], [−6, 3]], so w = (1/6)(70 − 66, −30 + 33) = (2/3, 1/2). The best line is y = 0.667 + 0.5x. In real code, solve the system with np.linalg.solve or lstsq instead of forming the inverse: it is faster and more accurate.
</details>

## Code output

```
I @ M: [[3, 1], [2, 1]] | M @ I: [[3, 1], [2, 1]]
A - 3I: [[-1, 1], [1, -1]]
M transpose: [[3, 2], [1, 1]] | (M^T)^T == M: True
A symmetric: True | M symmetric: False
(AM)^T == M^T A^T: True
x^T y (1x1): [[11]] | x y^T (2x2): [[3, 4], [6, 8]]
det M: 1.0 | M inverse: [[1, -1], [-2, 3]]
M @ M_inv: [[1, 0], [0, 1]]
M @ (1,1): [4, 3] | M_inv @ (4,3): [1, 1]
det B: 10.0 | B inverse x 10: [[3, -1], [-2, 4]]
B @ B_inv: [[1.0, 0.0], [0.0, 1.0]]
det S: 0.0 | S @ (2,-1): [0, 0] | S @ (0,0): [0, 0]
Q^T Q: [[1.0, 0.0], [0.0, 1.0]] | det Q: 1.0
Q @ (3,4): [-1.4, 4.8] | length: 5.0
Q inverse == Q^T: True
reflection det: -1.0
X^T X: [[3, 6], [6, 14]] | X^T y: [5, 11] | det: 6.0
weights (intercept, slope): [0.667, 0.5] | lstsq agrees: True
det(MB) = det M * det B: 10.0 = 10.0
```

NumPy works in floating point, so an inverse can print as 0.9999999 or −0.0; the script rounds those away.
