# Module 1.10 — One matrix, every lens: the linear algebra recap

Block 1 ends with one small matrix, A = [[2, 1], [1, 2]], taken through every idea in the block. Each stop is a station, the same matrix answers nine questions, and the recap ends on one map: data, actions and structure.

| Field | Value |
| --- | --- |
| Spine position | Block 1, Linear algebra · Module 1.10 (recap) |
| Builds on | Every module of Block 1 |
| Sets up | Block 2, calculus: how models learn from their mistakes |
| Hook | One matrix, every lens |
| Code | [m110_recap.py](m110_recap.py) checks all nine stations |
| Explainer video | [Watch (4 min 24 s)](https://d2ol7oe51mr4n9.cloudfront.net/user_3EolX9F2UAt6xgoU7HbryvfmBGS/334e6dc8-c634-442f-a498-adff06b05d90.mp4) |

## Learning goals

1. Read one matrix as data, as an action and as structure.
2. Compute its dot product, norms, eigenvalues, singular values, determinant and rank, and say what each number means.
3. Explain how the nine stations connect, and which ML method lives at each one.

## The nine stations

Every station uses the same A = [[2, 1], [1, 2]].

| Station | Module | What A tells us | The number | Where ML uses it |
| --- | --- | --- | --- | --- |
| 1. Vector | 1.1 | Each column is a list of numbers and an arrow | (2, 1) and (1, 2) | Every data point is a vector |
| 2. Dot product | 1.2 | How much the two columns agree | 2·1 + 1·2 = 4 | Similarity, attention, every neuron |
| 3. Norm | 1.3 | How long each column is | √5 ≈ 2.24 | Distances, regularisation |
| 4. Matrix as a machine | 1.4 | The basis arrows (1, 0) and (0, 1) land on the columns | A(1, 0) = (2, 1) | Every neural-network layer |
| 5. Eigenvectors | 1.5 | The diagonals never turn | A(1, 1) = 3·(1, 1), A(1, −1) = 1·(1, −1) | PCA, PageRank, stability |
| 6. Toolkit | 1.6 | A = Aᵀ, it has an inverse, eigenvectors at right angles | A⁻¹ = (1/3)[[2, −1], [−1, 2]] | Covariance matrices, solving |
| 7. SVD | 1.7 | Rotate, stretch, rotate | Singular values 3 and 1 | Compression, recommenders |
| 8. Determinant and rank | 1.8 | The unit square becomes area 3; nothing is crushed | det 3, rank 2 | Invertibility, PCA: the top component keeps 3/4 of the variance |
| 9. Ax = b | 1.9 | The columns span the plane; one of each builds (3, 3) | x = (1, 1), null space {0} | Regression, linear systems |

The numbers check each other: det A = 3 · 1, the product of the eigenvalues, and because A is symmetric with positive eigenvalues, its singular values are the same 3 and 1.

## The map: data, actions, structure

Step back from the stations and three roles remain.

- **Data.** Vectors hold data: a point, an image, a word embedding. Dot products and norms compare them.
- **Actions.** Matrices act on data: they move, stretch and combine vectors. Solving Ax = b runs the action backwards.
- **Structure.** Eigenvectors, singular values, the determinant and rank reveal what an action really does: the directions it keeps, how much it stretches, and what it crushes.

Every application grows from the structure. PCA keeps the strongest directions, regression projects onto the column space, recommenders keep the top singular values, and PageRank finds the eigenvector with eigenvalue 1.

**The one sentence.** Linear algebra is the language machine learning uses to describe data and to move it around.

**Teach it back.** Pick any station and explain, with A only, how it connects to the station before it and the one after it.

## Exercises

Run your own matrix through the stations: B = [[3, 1], [1, 3]]. Each answer was checked in NumPy.

1. **Dot product and angle.** Find the dot product of B’s columns and the cosine of the angle between them.
   <details><summary>Answer</summary>(3, 1) · (1, 3) = 6. Each column has length √10, so cos θ = 6/10 = 0.6.</details>
2. **Eigenvectors.** Check that (1, 1) and (1, −1) are eigenvectors of B and find their eigenvalues.
   <details><summary>Answer</summary>B(1, 1) = (4, 4) = 4·(1, 1) and B(1, −1) = (2, −2) = 2·(1, −1). Eigenvalues 4 and 2.</details>
3. **Determinant and rank.** Find det B two ways and the rank.
   <details><summary>Answer</summary>3·3 − 1·1 = 8, and 4 · 2 = 8. Not zero, so rank 2.</details>
4. **SVD.** What are B’s singular values, and why?
   <details><summary>Answer</summary>4 and 2: B is symmetric with positive eigenvalues, so its singular values equal its eigenvalues.</details>
5. **Inverse.** Find B⁻¹ and det(B⁻¹).
   <details><summary>Answer</summary>B⁻¹ = (1/8)[[3, −1], [−1, 3]], det = 1/8.</details>
6. **PCA.** Read B as a covariance. What share of the variance does the top component keep?
   <details><summary>Answer</summary>4 / (4 + 2) = 2/3 ≈ 67%, along the diagonal (1, 1).</details>
7. **Solve.** Solve Bx = (4, 4). How many solutions are there?
   <details><summary>Answer</summary>x = (1, 1), one of each column. The null space is only zero, so it is the only solution.</details>
8. **A squashed lens.** Take S = [[2, 4], [1, 2]]. Which stations change?
   <details><summary>Answer</summary>det S = 0 and rank 1: the plane is crushed onto the line through (2, 1). There is no inverse, one eigenvalue is 0, one singular value is 0, and Sx = b has either no solution or infinitely many.</details>

## Code

[m110_recap.py](m110_recap.py) prints:

```
1  vectors (columns): [2 1] [1 2]
2  dot product of the columns: 4
3  norm of each column: 2.236 = sqrt(5): True
4  basis arrows land on the columns: [2 1] [1 2]
5  eigenvalues: [1. 3.]  A(1, 1) = [3 3]  A(1, -1) = [ 1 -1]
6  symmetric: True  inverse: [[0.667, -0.333], [-0.333, 0.667]]  eigenvectors perpendicular: True
7  singular values: [3. 1.]  U S V^T == A: True
8  determinant: 3.0  rank: 2  = product of eigenvalues: 3.0
   as a covariance, variance kept by the top component: 0.75
9  solve A x = (3, 3): [1. 1.]  null space dimension: 0
```
