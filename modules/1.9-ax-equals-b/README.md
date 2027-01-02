# Module 1.9 — Ax = b, the whole story

When does Ax = b have a solution, and what do we do when it doesn't? Answering that one question brings in span, basis, independence, the null space, elimination, least squares and eigenbases, and it shows that linear regression, PCA and PageRank are one idea.

| Field | Value |
| --- | --- |
| Spine position | Block 1, Linear algebra · Module 1.9 |
| Builds on | 1.4 matrices as machines · 1.5 eigenvectors and power iteration · 1.6 transpose · 1.7 SVD · 1.8 rank, covariance and PCA |
| Sets up | 1.10 linear algebra recap · linear regression · Markov chains |
| Hook | When does Ax = b have a solution? |
| Code | [m19_ax_equals_b.py](m19_ax_equals_b.py) checks every number in the lesson |
| Explainer video | [Watch (7 min 13 s)](https://d2ol7oe51mr4n9.cloudfront.net/user_3EolX9F2UAt6xgoU7HbryvfmBGS/0de862f5-cae2-46d5-b56c-e47d5b9153d0.mp4) |

## Learning goals

1. Read Ax = b by rows (lines crossing) and by columns (a recipe that builds b).
2. Say what the span, a basis and the rank are, and test columns for independence.
3. Find the null space and explain one, none or infinitely many solutions.
4. Solve a 3 × 3 system by elimination, read the pivots and write A = LU.
5. Fit a best line with the normal equations AᵀA x = Aᵀb and explain it as a projection.
6. Use an eigenbasis A = PDP⁻¹, and find a PageRank as the eigenvector with eigenvalue 1.

## Definitions

A is an m × n matrix, x has n entries and b has m entries.

| Term | Definition | In one line |
| --- | --- | --- |
| Linear system | Ax = b: m equations in n unknowns. | A recipe question |
| Column picture | Ax is x₁ times column 1 plus … plus xₙ times column n. | Mix the columns to build b |
| Span | Every vector you can build from a set of vectors with some mix of them. | Everywhere you can reach |
| Linear independence | No vector in the set is a mix of the others; only the zero mix gives zero. | No passengers |
| Basis | An independent set that spans the space. | The smallest full kit |
| Column space C(A) | The span of the columns of A: every b for which Ax = b has a solution. | What A can reach |
| Rank | The number of vectors in a basis of C(A); also the number of pivots. | Directions kept |
| Null space N(A) | Every x with Ax = 0. | What A crushes |
| Rank–nullity theorem | rank(A) + dim N(A) = n, the number of columns. | Kept plus lost = all |
| Row echelon form | The staircase that elimination produces: zeros below each pivot. | The staircase |
| Pivot | The first non-zero entry in each row of the staircase. | One kept direction |
| LU factorisation | A = LU: L holds the elimination multipliers (lower triangular), U is the staircase (upper triangular). | Elimination, remembered |
| Projection | The point of C(A) closest to b; the error b − p is perpendicular to every column. | Nearest reachable point |
| Normal equations | AᵀA x = Aᵀb, the least-squares solution when Ax = b has none. | How regression fits |
| Eigenbasis / diagonalisation | A basis of eigenvectors; then A = PDP⁻¹ with D diagonal. | The basis where A only stretches |
| Defective matrix | Too few independent eigenvectors for an eigenbasis, such as the shear [[1, 1], [0, 1]]. | No eigenbasis |
| Markov matrix | Non-negative entries, each column summing to 1: probabilities of moving between states. | Where the surfer goes next |
| PageRank | The eigenvector with eigenvalue 1 of the link matrix, scaled to sum to 1. | Where the surfer ends up |
| Four fundamental subspaces | Column space, null space, row space C(Aᵀ) and left null space N(Aᵀ). The SVD gives an orthonormal basis for each. | The whole map |

## The lesson

One question runs through seven chapters: when does Ax = b have a solution, and what do we do when it doesn’t?

**1. Rows and columns.** x + y = 3 and x − y = 1. Row by row, these are two lines that cross at (2, 1). Column by column, the same system asks for the mix of A’s columns that builds b: 2·(1, 1) + 1·(1, −1) = (3, 1). Solving means finding that recipe.

**2. Span, basis, rank.** Everything the columns can build is their span. The columns of A point in different directions, so they span the whole plane. For the squash matrix S = [[1, 2], [2, 4]], column two is twice column one: the columns are dependent, and the column space C(S) is just the line through (1, 2). b = (3, 6) is on it and reachable; b = (3, 5) is not, so S x = (3, 5) has no solution. A basis is the smallest spanning set, and its size is the rank: 1 for S, 2 for A. Any space has many possible bases, and the choice matters: chapter 6 shows that the cleverest basis of all is made of eigenvectors.

**3. The null space.** S sends (2, −1) to zero, and with it the whole line through (2, −1): the null space N(S). Add any null-space vector to one solution and you get another, so S x = (3, 6) has infinitely many solutions x = (3, 0) + t·(2, −1). Rank + nullity = number of columns: 1 + 1 = 2.

**4. Elimination.** For A3 = [[1, 2, 1], [2, 5, 3], [1, 3, 3]] and b = (4, 10, 7), subtract 2·R1 and R1 from the rows below, then R2 from R3. The staircase has three pivots, so rank 3. Back-substitution gives z = 1, y = 1, x = 1. The multipliers fill L and the staircase is U:

```
A3 = L U = [[1, 0, 0],    [[1, 2, 1],
             [2, 1, 0],  ×  [0, 1, 1],
             [1, 1, 1]]     [0, 0, 1]]
```

**5. Least squares.** No line passes through (0, 6), (1, 0) and (2, 0): b = (6, 0, 0) is outside the column space of X = [[1, 0], [1, 1], [1, 2]]. Project b onto the column space instead; the error is perpendicular to every column, which gives the normal equations.

```
XᵀX x̂ = Xᵀb:   [[3, 3], [3, 5]] (c, m) = (6, 0)   →   y = 5 − 3t
```

The projection is p = (5, 2, −1) and the error e = (1, −2, 1). XᵀX has the same shape as the covariance matrix of Module 1.8.

**6. The best basis.** Back to the basis from chapter 2, with a twist: which basis makes a matrix simplest? Take the eigenvectors of Module 1.5 as the basis, and the matrix only stretches: [[2, 1], [1, 2]] = PDP⁻¹ with P = [[1, 1], [1, −1]] and D = diag(3, 1), so A¹⁰ = PD¹⁰P⁻¹ only needs 3¹⁰ = 59049. A shear [[1, 1], [0, 1]] has one eigenvector direction and no eigenbasis. PageRank: three pages with links A → B, A → C, B → C, C → A give the link matrix M. Repeated clicks r ← Mr settle on the eigenvector with eigenvalue 1: (0.4, 0.2, 0.4).

**7. The big picture.** Every matrix has four subspaces: row space and null space on the input side, column space and left null space on the output side. The SVD (Module 1.7) gives an orthonormal basis for each one: A vᵢ = σᵢ uᵢ. Solving, regression, PCA and PageRank all live on this one map.

**Teach it back.** Explain to a friend why a system can have one, none or infinitely many solutions, using only the words “column space” and “null space”.

## Exercises

1. **Rows and columns.** Solve 2x + y = 5, x − y = 1 and write b as a mix of the columns.
   <details><summary>Answer</summary>x = 2, y = 1. b = (5, 1) = 2·(2, 1) + 1·(1, −1).</details>
2. **Independent or not?** Are (1, 2, 3), (2, 4, 6) and (1, 0, 1) independent?
   <details><summary>Answer</summary>No: (2, 4, 6) = 2·(1, 2, 3). They span only a plane, so the rank is 2.</details>
3. **Reachable?** For S = [[1, 2], [2, 4]], is b = (2, 4) in the column space? Is b = (2, 5)?
   <details><summary>Answer</summary>(2, 4) = 2·(1, 2): yes. (2, 5) is not a multiple of (1, 2): no solution.</details>
4. **Null space.** Find the null space of [[1, 1, 1], [0, 1, 2]] and check rank + nullity.
   <details><summary>Answer</summary>From y = −2z and x = z: every multiple of (1, −2, 1). Rank 2 + nullity 1 = 3 columns.</details>
5. **Elimination.** Solve x + y + z = 6, 2x + 3y + z = 11, x + 2y + 3z = 14 by elimination.
   <details><summary>Answer</summary>R2 − 2R1 gives y − z = −1; R3 − R1 gives y + 2z = 8; subtract: 3z = 9. So z = 3, y = 2, x = 1.</details>
6. **Least squares.** Fit y = c + mt through (0, 1), (1, 2), (2, 2).
   <details><summary>Answer</summary>XᵀX = [[3, 3], [3, 5]], Xᵀb = (5, 6). Solving gives m = 1/2 and c = 7/6, so y = 7/6 + t/2.</details>
7. **Diagonalise.** Write [[4, 1], [2, 3]] as PDP⁻¹.
   <details><summary>Answer</summary>Eigenvalues 5 and 2, eigenvectors (1, 1) and (1, −2). P = [[1, 1], [1, −2]], D = diag(5, 2).</details>
8. **PageRank.** Two pages: A links to B, and B links to both A and B. Find the PageRank.
   <details><summary>Answer</summary>M = [[0, 1/2], [1, 1/2]]. M r = r gives r_A = r_B / 2, so r = (1/3, 2/3): B is the more important page.</details>

## Code

[m19_ax_equals_b.py](m19_ax_equals_b.py) prints:

```
solution: [2. 1.]
column recipe 2*col1 + 1*col2: [3 1]
rank A: 2  rank S: 1
col2 = 2 * col1: True
S @ (2, -1): [0 0]
  x0 + t*n = [3 0] -> [3 6]
  x0 + t*n = [ 5 -1] -> [3 6]
  x0 + t*n = [-1  2] -> [3 6]
rank + nullity = columns: 1 + 1 = 2
L @ U == A3: True
pivots: [1. 1. 1.]  rank: 3
solution: [1. 1. 1.]
normal equations: [[3. 3.]
 [3. 5.]] [6. 0.] -> [ 5. -3.]
lstsq agrees: [ 5. -3.]
projection: [ 5.  2. -1.]  error: [ 1. -2.  1.]  error . columns: [0. 0.]
eigenvalues: [1. 3.]  P D P^-1 == E: True
E^10 via D^10: [[29525. 29524.]
 [29524. 29525.]]
shear eigenvalues: [1. 1.]  rank of (shear - I): 1
PageRank after 50 clicks: [0.4 0.2 0.4]
eigenvector for eigenvalue 1: [0.4 0.2 0.4]
singular values: [5. 0.]
column space basis: [-0.447 -0.894]  left null space: [-0.894  0.447]
row space basis: [-0.447 -0.894]  null space: [-0.894  0.447]
```
