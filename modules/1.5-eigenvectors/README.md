# Module 1.5 — Eigenvectors: the arrows that never turn

Most arrows get turned by a matrix. A few special ones only stretch, shrink or flip: those are the eigenvectors, and the stretch factor is the eigenvalue.

| Field | Value |
| --- | --- |
| Spine position | Block 1, Linear algebra · Module 1.5 of 35 |
| Builds on | 1.4 Matrices as machines · det = 0 means the plane collapses |
| Sets up | PCA, spectral methods, stability of training |
| Hook | Some arrows refuse to turn. |
| Code | [m15_eigen.py](m15_eigen.py) checks every exercise |
| Explainer video | [Watch (4 min 20 s)](https://d2ol7oe51mr4n9.cloudfront.net/user_3EolX9F2UAt6xgoU7HbryvfmBGS/8f2b7bdf-64e0-449d-9f06-d7893b731d5a.mp4) |

## Learning goals

1. State Av = λv in words: A keeps v on its own line and scales it by λ.
2. Check whether a vector is an eigenvector by multiplying it out.
3. Find the eigenvalues of a 2×2 matrix from det(A − λI) = 0, and explain why that equation links back to det = 0 in Module 1.4.
4. Read λ: bigger than 1 stretches, between 0 and 1 shrinks, negative flips, and a rotation has no real eigenvectors at all.
5. Explain why applying a matrix again and again lines every arrow up with the top eigenvector, and why that is the idea behind PCA.

## Definitions

A is a square n×n matrix throughout.

| Term | Definition |
| --- | --- |
| Eigenvector | A non-zero vector v such that Av = λv for some scalar λ. |
| Eigenvalue | The scalar λ in Av = λv. |
| Eigenpair | An eigenvalue together with one of its eigenvectors, written (λ, v). |
| Characteristic equation | det(A − λI) = 0. Its roots are exactly the eigenvalues of A. |
| Eigenspace | For one eigenvalue λ, the set of all its eigenvectors together with the zero vector: the null space of A − λI. |

Any non-zero multiple of an eigenvector is also an eigenvector for the same λ, so eigenvectors are usually reported scaled to length 1.

## The lesson

**Most arrows turn.** A matrix is a machine that moves every arrow in space. Send a whole fan of arrows through it and almost every one gets knocked off its line. A few special arrows refuse: they stay on their own line and only get longer, shorter or flipped. Those are the eigenvectors.

**The equation.**

$$A\mathbf{v} = \lambda\,\mathbf{v}, \qquad \mathbf{v} \neq \mathbf{0}$$

The left side is the machine at work. The right side is just v, scaled. The number λ (lambda) is the eigenvalue: how much the arrow is stretched.

**One matrix, two special arrows.** Take A = [[2, 1], [1, 2]]. The diagonal arrow (1, 1) comes out as (3, 3): same line, three times longer, so λ = 3. The arrow (1, −1) comes out unchanged: λ = 1. Now try (1, 0): it comes out as (2, 1). It turned, so it is not an eigenvector.

**Reading lambda.** Bigger than 1, the arrow stretches. Between 0 and 1, it shrinks. Exactly 1, it stays put. Negative, it flips and points the other way. Zero, it is crushed to nothing.

**How to find them.** Rewrite the equation as (A − λI)v = 0. A non-zero arrow is being sent to zero, which only happens when the machine collapses the plane. Module 1.4 told us when that happens: when the determinant is zero.

$$\det(A - \lambda I) = 0 \;\Rightarrow\; (2-\lambda)^2 - 1 = 0 \;\Rightarrow\; \lambda = 3 \text{ or } \lambda = 1$$

Two free checks: the eigenvalues add up to the diagonal sum (3 + 1 = 4), and they multiply to the determinant (3 × 1 = 3).

**A machine with none.** A 90-degree rotation turns every arrow. It has no real eigenvectors, and the algebra agrees: λ² + 1 = 0 has no real solution.

**Why ML cares.** Apply A again and again to almost any arrow and it swings towards the eigenvector with the largest eigenvalue, because that direction grows fastest. That is power iteration, the method behind the original PageRank. In PCA, the eigenvectors of the covariance matrix are the principal components, and the eigenvalues tell you how much of the data's variance each one carries.

**Teach it back without notes:** What does Av = λv say in words? Is (1, 0) an eigenvector of [[2, 1], [1, 2]]? Why does det(A − λI) = 0 find the eigenvalues? What does a negative eigenvalue do? Why does PCA care?

## Worked exercises

**1. Check an eigenvector.** A = [[2, 1], [1, 2]]. Is (1, 1) an eigenvector? If so, what is λ?

<details><summary>Solution</summary>

A(1, 1) = (3, 3) = 3·(1, 1). Yes, with λ = 3.
</details>

**2. Spot a non-eigenvector.** Same A. Is (1, 0) an eigenvector?

<details><summary>Solution</summary>

A(1, 0) = (2, 1). That is not a multiple of (1, 0): the arrow turned. No.
</details>

**3. A second special arrow.** Same A. Check (1, −1).

<details><summary>Solution</summary>

A(1, −1) = (2 − 1, 1 − 2) = (1, −1). Yes, with λ = 1.
</details>

**4. Find eigenvalues from scratch.** B = [[4, 1], [2, 3]].

<details><summary>Solution</summary>

det(B − λI) = (4 − λ)(3 − λ) − 2 = λ² − 7λ + 10 = (λ − 5)(λ − 2). So λ = 5 or λ = 2. Check: trace 7 = 5 + 2, det 10 = 5 × 2.
</details>

**5. Find the eigenvectors.** For B, find a vector for each eigenvalue.

<details><summary>Solution</summary>

λ = 5: B − 5I = [[−1, 1], [2, −2]], so −x + y = 0 and v = (1, 1). Check: B(1, 1) = (5, 5). λ = 2: B − 2I = [[2, 1], [2, 1]], so 2x + y = 0 and v = (1, −2). Check: B(1, −2) = (2, −4) = 2·(1, −2).
</details>

**6. Flips.** D = [[3, 0], [0, −2]]. Name the eigenvectors and describe what each eigenvalue does.

<details><summary>Solution</summary>

e₁ with λ = 3: stretched three times. e₂ with λ = −2: doubled in length and flipped to point down. For a diagonal matrix, the eigenvalues sit on the diagonal.
</details>

**7. No real eigenvectors.** R = [[0, −1], [1, 0]], a 90-degree rotation. Find its eigenvalues.

<details><summary>Solution</summary>

det(R − λI) = λ² + 1 = 0, so λ = ±i. There is no real solution: every arrow gets turned, so none stays on its line.
</details>

**8. Power iteration and PCA.** Apply A = [[2, 1], [1, 2]] to (1, 0) three times. Where is the arrow heading? If A were a covariance matrix, what share of the variance would the first principal component carry?

<details><summary>Solution</summary>

(1, 0) → (2, 1) → (5, 4) → (14, 13). The direction swings towards (1, 1), the eigenvector with the largest eigenvalue. As a covariance matrix, the first principal component points along (1, 1) and carries 3 / (3 + 1) = 75% of the variance.
</details>

## Code output

```
A @ (1, 1)  : [3 3]  -> 3 x (1, 1)
A @ (1, -1) : [ 1 -1]  -> 1 x (1, -1)
A @ (1, 0)  : [2 1]  -> turned, not an eigenvector
eigenvalues : [3. 1.]
eigenvectors (columns, unit length):
 [[ 0.707 -0.707]
 [ 0.707  0.707]]
trace 4 = sum 4.0 | det 3.0 = product 3.0
B eigenvalues: [5. 2.] | B @ (1,1): [5 5] | B @ (1,-2): [ 2 -4]
rotation eigenvalues: [0.+1.j 0.-1.j]
A^1 (1,0) = [2 1]  direction [0.894 0.447]
A^2 (1,0) = [5 4]  direction [0.781 0.625]
A^3 (1,0) = [14 13]  direction [0.733 0.68 ]
A^4 (1,0) = [41 40]  direction [0.716 0.698]
A^5 (1,0) = [122 121]  direction [0.71  0.704]
PC1 share of variance: 0.75
```

NumPy may return an eigenvector with its sign flipped: −v is the same eigenvector.
