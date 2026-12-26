# Module 1.7 — SVD: every matrix is rotate, stretch, rotate

Every matrix, of any shape, does three simple things in a row: it rotates, stretches along the axes, and rotates again. That split, A = UΣVᵀ, is the singular value decomposition (SVD), and it uses every tool from Modules 1.4 to 1.6.

| Field | Value |
| --- | --- |
| Spine position | Block 1, Linear algebra · Module 1.7 of 35 |
| Builds on | 1.4 determinants · 1.5 eigenvectors of symmetric matrices · 1.6 transpose and orthogonal matrices |
| Sets up | 1.8 linear algebra recap, PCA, low-rank models (recommenders, LoRA), image compression |
| Hook | Every matrix: rotate, stretch, rotate. |
| Code | [m17_svd.py](m17_svd.py) checks every exercise |
| Explainer video | [Watch (4 min 24 s)](https://d2ol7oe51mr4n9.cloudfront.net/user_3EolX9F2UAt6xgoU7HbryvfmBGS/63246f29-7424-4f87-bd0e-5532d543431d.mp4) |

## Learning goals

1. Read A = UΣVᵀ as rotate, stretch, rotate, and say what each factor does.
2. Explain the singular values as the half-axes of the ellipse that A makes from the unit circle.
3. Find the SVD of a 2×2 matrix by hand from the eigenvalues and eigenvectors of AᵀA.
4. Read the rank from the singular values, and say why a zero singular value means no inverse.
5. Build the best rank-k approximation by keeping the largest singular values, and measure what it keeps.

## Definitions

A is any m×n matrix with real entries.

| Term | Definition |
| --- | --- |
| Singular value decomposition | A = UΣVᵀ, with U an m×m orthogonal matrix, V an n×n orthogonal matrix and Σ an m×n matrix that is zero except on its diagonal. |
| Singular values σ₁ ≥ σ₂ ≥ … ≥ 0 | The diagonal entries of Σ, sorted from largest to smallest. They are the square roots of the eigenvalues of AᵀA. |
| Right singular vectors | The columns vᵢ of V: unit eigenvectors of AᵀA, at right angles to each other. |
| Left singular vectors | The columns uᵢ of U: for each σᵢ > 0, uᵢ = Avᵢ / σᵢ. They are unit eigenvectors of AAᵀ. |
| Rank | The number of singular values that are not zero: how many independent directions survive A. |
| Rank-k approximation | Aₖ = σ₁u₁v₁ᵀ + … + σₖuₖvₖᵀ, keeping only the k largest singular values. No other matrix of rank k is closer to A (the Eckart–Young theorem). |

The key equation is Avᵢ = σᵢuᵢ: A sends each right singular vector to a left singular vector, scaled by its singular value. Signs are not unique: flipping both vᵢ and uᵢ gives the same A, so software may print minus signs.

## The lesson

**The claim.** Take any matrix at all, square or not. It can always be written as three steps: a rotation, then a stretch along the axes, then another rotation.

$$A = U\,\Sigma\,V^{\mathsf T}$$

Read it from the right, the way A acts on a vector x: Vᵀ turns x, Σ stretches each axis by its own amount, and U turns the result into place. U and V are the orthogonal matrices of Module 1.6, so they never change lengths (strictly, either can include a reflection). All of the stretching lives in Σ.

**Circle to ellipse.** Send the unit circle through A. Vᵀ only spins it, so it is still a circle. Σ stretches it into an ellipse: σ₁ along one axis, σ₂ along the other. U tilts the ellipse into place. The singular values are the lengths of the ellipse's half-axes, sorted from largest to smallest.

**Finding the pieces.** Take A = [[3, 0], [4, 5]]. The trick is AᵀA, which is symmetric, so by Module 1.5 its eigenvectors meet at right angles.

$$A^{\mathsf T}A = \begin{pmatrix} 25 & 20 \\ 20 & 25 \end{pmatrix}, \qquad \lambda = 45,\ 5, \qquad \sigma_1 = \sqrt{45} = 3\sqrt5 \approx 6.71, \quad \sigma_2 = \sqrt5 \approx 2.24$$

The eigenvectors of AᵀA, (1, 1)/√2 and (1, −1)/√2, are the columns of V. Each column of U is uᵢ = Avᵢ / σᵢ: here (1, 3)/√10 and (3, −1)/√10, again at right angles.

**Two free checks.** The singular values multiply to |det A|: 3√5 × √5 = 15 = 3×5 − 0×4. Their squares add up to the sum of every entry squared: 45 + 5 = 50 = 9 + 0 + 16 + 25.

**Rank and the zero singular value.** The squash matrix S = [[1, 2], [2, 4]] from Module 1.6 has singular values 5 and 0. A zero singular value means one direction is crushed flat, which is exactly why S has no inverse. The rank is the number of non-zero singular values: here 1. In fact S = 5 · u vᵀ with u = v = (1, 2)/√5, a single stretched direction.

**Keep the big ones.** Write A as a sum of simple pieces, A = σ₁u₁v₁ᵀ + σ₂u₂v₂ᵀ. Large singular values carry most of the matrix; small ones carry fine detail. Keeping only the first piece gives the best rank-1 approximation:

$$A_1 = \sigma_1 u_1 v_1^{\mathsf T} = \begin{pmatrix} 1.5 & 1.5 \\ 4.5 & 4.5 \end{pmatrix}$$

It keeps σ₁² / (σ₁² + σ₂²) = 45/50 = 90% of the total, and the error left over is exactly σ₂² = 5. In a 40×40 test image, the top 10 of 40 singular values keep 99.7% of the energy.

**Why ML cares.** PCA is usually computed as the SVD of the centred data matrix: the right singular vectors are the principal components. Recommender systems find hidden tastes as the top singular directions of a ratings matrix. LoRA fine-tunes large language models by learning low-rank updates, the same idea as keeping a few big singular values.

**Teach it back without notes:** What do U, Σ and V each do? What are the singular values of a matrix geometrically? How do you get them from AᵀA? What does a zero singular value tell you? Why is keeping the largest singular values a good compression?

## Worked exercises

All on A = [[3, 0], [4, 5]] unless stated.

**1. Read an SVD.** A matrix has Σ = diag(3, 1). What does it do to the unit circle?

<details><summary>Solution</summary>

It turns the circle (no visible change), stretches it into an ellipse with half-axes 3 and 1, then turns that ellipse into place. The longest arrow it makes has length 3, the shortest length 1.
</details>

**2. Build AᵀA.** Compute AᵀA.

<details><summary>Solution</summary>

Aᵀ = [[3, 4], [0, 5]], so AᵀA = [[9 + 16, 0 + 20], [0 + 20, 0 + 25]] = [[25, 20], [20, 25]]. It is symmetric, as AᵀA always is.
</details>

**3. Singular values.** Find the eigenvalues of AᵀA and the singular values of A.

<details><summary>Solution</summary>

det(AᵀA − λI) = (25 − λ)² − 400 = 0, so 25 − λ = ±20 and λ = 45 or 5. The singular values are σ₁ = √45 = 3√5 ≈ 6.71 and σ₂ = √5 ≈ 2.24.
</details>

**4. The columns of V.** Find unit eigenvectors of AᵀA.

<details><summary>Solution</summary>

For λ = 45, AᵀA − 45I = [[−20, 20], [20, −20]], so v₁ = (1, 1)/√2. For λ = 5, v₂ = (1, −1)/√2. They are at right angles: 1 − 1 = 0.
</details>

**5. The columns of U.** Use uᵢ = Avᵢ / σᵢ.

<details><summary>Solution</summary>

Av₁ = (3, 9)/√2, and dividing by 3√5 gives u₁ = (1, 3)/√10. Av₂ = (3, −1)/√2, and dividing by √5 gives u₂ = (3, −1)/√10. Check: u₁·u₂ = (3 − 3)/10 = 0.
</details>

**6. Two checks.** Confirm σ₁σ₂ = |det A| and σ₁² + σ₂² = the sum of the entries squared.

<details><summary>Solution</summary>

3√5 × √5 = 15 and det A = 15 − 0 = 15. 45 + 5 = 50 and 9 + 0 + 16 + 25 = 50.
</details>

**7. Rank from singular values.** S = [[1, 2], [2, 4]]. Find its singular values and its rank.

<details><summary>Solution</summary>

SᵀS = [[5, 10], [10, 20]], with eigenvalues 25 and 0, so σ = 5 and 0. One non-zero singular value: rank 1. S = 5 · u vᵀ with u = v = (1, 2)/√5, and the zero singular value is why S has no inverse.
</details>

**8. Keep the big one.** Build A₁ = σ₁u₁v₁ᵀ. What share of the total does it keep, and how large is the error?

<details><summary>Solution</summary>

σ₁u₁v₁ᵀ = 3√5 · (1, 3)/√10 · (1, 1)/√2 = (3/2) · [[1, 1], [3, 3]] = [[1.5, 1.5], [4.5, 4.5]]. It keeps 45/50 = 90%. The error A − A₁ = [[1.5, −1.5], [−0.5, 0.5]] has squared size 2.25 + 2.25 + 0.25 + 0.25 = 5 = σ₂², exactly what was dropped.
</details>

## Code output

```
singular values: [6.708 2.236]
U:
 [[-0.316 -0.949]
 [-0.949  0.316]]
V transpose:
 [[-0.707 -0.707]
 [-0.707  0.707]]
U @ diag(s) @ Vt == A: True
A^T A: [[25.0, 20.0], [20.0, 25.0]] | eigenvalues: [45.0, 5.0]
square roots: [6.708, 2.236]
U and V orthogonal: True True
product of singular values: 15.0 | |det A|: 15.0
sum of squares: 50.0 | sum of entries squared: 50.0
rank-1 approximation: [[1.5, 1.5], [4.5, 4.5]]
share kept by the first singular value: 0.9
error squared: 5.0 = second singular value squared: 5.0
B singular values: [5.0, 0.0] | rank: 1
image: top  1 of 40 singular values keep 63.4% of the energy
image: top  5 of 40 singular values keep 93.6% of the energy
image: top 10 of 40 singular values keep 99.7% of the energy
image: top 20 of 40 singular values keep 100.0% of the energy
```

NumPy returns u₁ = −(1, 3)/√10 and v₁ = −(1, 1)/√2: both signs flipped together, which gives the same A. The same holds for u₂ and v₂.
