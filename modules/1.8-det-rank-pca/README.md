# Module 1.8 — How much space does a matrix keep? Determinants, rank and dimensionality reduction

The determinant measures how much a matrix scales area or volume. Rank counts the directions that survive. The covariance matrix and PCA apply the same idea to data: keep the directions where the data really spreads, and drop the rest.

| Field | Value |
| --- | --- |
| Spine position | Block 1, Linear algebra · Module 1.8 |
| Builds on | 1.4 determinants as a formula · 1.5 eigenvectors · 1.6 inverse · 1.7 SVD and rank |
| Sets up | 1.9 linear algebra recap · PCA in practice · multicollinearity · Gaussian models |
| Hook | How much space does a matrix keep? |
| Code | [m18_det_rank_pca.py](m18_det_rank_pca.py) checks every exercise |
| Explainer video | [Watch (5 min 12 s)](https://d2ol7oe51mr4n9.cloudfront.net/user_3EolX9F2UAt6xgoU7HbryvfmBGS/8b0fa79a-5d6a-4b7f-ba26-2bd582521bbc.mp4) |

## Learning goals

1. Read a determinant as the area a matrix gives the unit square, and its sign as a flip.
2. Use det(AB) = det(A) · det(B) and det(A⁻¹) = 1 / det(A).
3. Explain why det = 0 means singular, with no inverse.
4. Find the rank of a matrix and say what it flattens space onto.
5. Build a covariance matrix and read its diagonal, off-diagonal, eigenvalues and determinant.
6. Reduce two features to one with PCA and say how much variance is kept.

## Definitions

A is a square n × n matrix.

| Term | Definition |
| --- | --- |
| Determinant, det(A) | The signed area (2D) or volume (3D) that A gives the unit square or cube. For [[a, b], [c, d]], det = ad − bc. |
| Negative determinant | A flips orientation, like a mirror; the absolute value is still the area scale. |
| Product rule | det(AB) = det(A) · det(B) |
| Inverse rule | det(A⁻¹) = 1 / det(A), defined only when det(A) ≠ 0 |
| Singular matrix | det(A) = 0. It crushes space into fewer dimensions, so no inverse exists. |
| Rank | The number of independent columns; also the number of non-zero singular values. |
| Full rank | Rank n for an n × n matrix; the same as det ≠ 0. |
| Centred data | Data with each feature's mean subtracted. |
| Covariance matrix | For centred data X with n rows, C = XᵀX / (n − 1). Diagonal: variances. Off-diagonal: covariances. |
| Principal components | The eigenvectors of C, ordered by eigenvalue; each eigenvalue is the variance along its direction. |
| Dimensionality reduction (PCA) | Project the data onto the top k principal components and drop the rest. |
| Explained variance | (λ₁ + … + λₖ) / (λ₁ + … + λₙ), the share kept by the top k components. |

The thread through it all: det(C) = λ₁ · λ₂ · … · λₙ. A covariance with one tiny eigenvalue has a tiny determinant, is nearly singular, and has a direction PCA can drop.

## The lesson

**1. The determinant is an area.** A = [[3, 1], [1, 2]] sends the basis arrows to (3, 1) and (1, 2). The unit square becomes a parallelogram of area det A = 3·2 − 1·1 = 5. Swap the columns and det = −5: same area, flipped.

**2. Products multiply, inverses divide.** B = [[2, 0], [0, 1]] doubles areas. Applying B then A scales areas by 2 · 5 = 10, in either order: det(AB) = det(BA) = 10. The inverse must bring area 5 back to 1, so det(A⁻¹) = 1/5.

**3. Zero means singular.** 1 / 0 does not exist, so a matrix with det = 0 has no inverse. S = [[1, 2], [2, 4]] crushes the plane onto the line through (1, 2); different points land on the same spot and cannot be separated again.

**4. Rank counts what survives.** S keeps one direction: rank 1. In 3D, [[1, 0, 1], [0, 1, 1], [1, 1, 2]] flattens space onto a plane: rank 2, volume 0. Rank equals the number of non-zero singular values (Module 1.7), and an n × n matrix has det ≠ 0 exactly when its rank is n.

**5. The covariance matrix is the shape of a data cloud.** For the centred points (−3, −2), (−1, 0), (0, 0), (1, 2), (3, 0): XᵀX = [[20, 8], [8, 8]] and C = XᵀX / 4 = [[5, 2], [2, 2]]. Variances 5 and 2 sit on the diagonal; the covariance 2 says the features rise together. C is symmetric, so its eigenvectors are perpendicular: (2, 1)/√5 with eigenvalue 6 and (1, −2)/√5 with eigenvalue 1. det C = 6 · 1 = 6 measures how much area the cloud spreads over.

**6. Dimensionality reduction keeps the long axis.** Project every point onto (2, 1)/√5: one number per point instead of two, keeping 6/7 ≈ 86% of the variance. When two features are near copies, the second eigenvalue is near zero, det C is near zero, and that direction can be dropped with almost no loss.

**Why ML cares.** PCA compresses and denoises features before training and makes 2D plots of high-dimensional data. A nearly singular covariance (or XᵀX) flags redundant features, the multicollinearity that makes regression weights unstable. Gaussian models use det(C) and C⁻¹ in every likelihood.

## Exercises

1. What area does [[2, 1], [0, 3]] give the unit square?
   <details><summary>Answer</summary>det = 2·3 − 1·0 = 6.</details>
2. Find det [[0, 1], [1, 0]] and say what the matrix does.
   <details><summary>Answer</summary>det = −1: it swaps the axes, same area, mirrored.</details>
3. With A = [[3, 1], [1, 2]] and B = [[2, 0], [0, 1]], find det(AB), det(BA) and det(A²).
   <details><summary>Answer</summary>10, 10 and 25. AB ≠ BA, but their determinants agree.</details>
4. Find det(A⁻¹) and det(2A).
   <details><summary>Answer</summary>1/5, and 2² · 5 = 20 for a 2 × 2 matrix.</details>
5. For which k is [[2, k], [4, 6]] singular?
   <details><summary>Answer</summary>12 − 4k = 0, so k = 3. The columns (2, 4) and (3, 6) are then parallel.</details>
6. Find the rank of [[1, 2, 3], [2, 4, 6], [1, 0, 1]].
   <details><summary>Answer</summary>Rank 2: row 2 is twice row 1, row 3 is independent. det = 0.</details>
7. Build the covariance matrix of (−3, −2), (−1, 0), (0, 0), (1, 2), (3, 0) and find its determinant.
   <details><summary>Answer</summary>C = [[5, 2], [2, 2]], det C = 6.</details>
8. Reduce the same data to one feature. How much variance is kept, and what is the score of (3, 0)?
   <details><summary>Answer</summary>Eigenvalues 6 and 1; 6/7 ≈ 85.7% kept. Score of (3, 0) on (2, 1)/√5: 6/√5 ≈ 2.683 (the sign can flip with the eigenvector).</details>

## Code

[m18_det_rank_pca.py](m18_det_rank_pca.py) prints:

```
det A: 5.0
parallelogram area: 5.0
det with columns swapped: -5.0
det AB: 10.0 det BA: 10.0
det A^-1: 0.2
det S: 0.0 rank S: 1
3x3 det: 0.0 rank: 2
singular values of S: [5. 0.]
column means: [0. 0.]
covariance:
 [[5. 2.]
 [2. 2.]]
same as X^T X / (n-1): True
eigenvalues: [1. 6.]
top eigenvector: [-0.894 -0.447]
det C: 6.0 = product of eigenvalues: 6.0
variance kept by one component: 0.8571
1D scores: [ 3.578  0.894  0.    -1.789 -2.683]
variance of the scores: 6.0
near-copy eigenvalues: [5.00000e-05 1.85578e+00] det: 9.77e-05
```
