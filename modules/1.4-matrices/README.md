# Module 1.4 — Matrices: machines that move space

A matrix is a machine that moves every vector in space. You can read the whole machine from where it sends the two basis arrows.

| Field | Value |
| --- | --- |
| Spine position | Block 1, Linear algebra · Module 1.4 of 35 |
| Builds on | 1.1 Vectors · 1.2 Dot product (each row of Av is a dot product) · 1.3 Norms (rotations keep length) |
| Sets up | 1.5 Eigenvectors: the directions a machine stretches but never turns |
| Hook | A matrix is a verb, not a table. |
| Carousel | 9 slides, 4:5, 2k, Modern Glass World, signature teal blazer ([carousel.md](carousel.md)) |
| Reel | 70 seconds, 7 blocks of 10 seconds ([reel.md](reel.md)) |
| Explainer video | 3 min 47 s, 1080p, Arli on camera and narrating ([video/](video/README.md)) |
| Code | [m14_matrices.py](m14_matrices.py) checks every exercise |

## Learning goals

1. Read a 2×2 matrix as "where e₁ lands" (column 1) and "where e₂ lands" (column 2).
2. Compute Av two ways: as a mix of columns, and as dot products with rows.
3. Explain why AB means "do B first, then A", and why AB ≠ BA.
4. Read the determinant as the factor by which areas scale, and spot when it is 0.
5. Point at Wx + b in a neural-network layer and say what the matrix does to the data.

## The lesson: Feynman teach-back script

**Beat 1: the verb.** Hello, gorgeous minds, Arli Bru here. Most people meet a matrix as a grid of numbers, a spreadsheet with ideas above its station. Today we fix that. A matrix is not a noun, it is a verb. It takes every arrow in space and moves it: stretches it, turns it, tilts it, squashes it. Learn to see the motion and you never have to memorise the grid again.

**Beat 2: two arrows tell the whole story.** In the flat plane, every arrow is built from two basic arrows: e₁, one step right, and e₂, one step up. If I tell you where the machine sends e₁ and e₂, you know where it sends everything. That is exactly what the matrix writes down: column one is where e₁ lands, column two is where e₂ lands.

$$A = \begin{pmatrix} 1 & 3 \\ 2 & -1 \end{pmatrix} \quad\Rightarrow\quad e_1 \mapsto \begin{pmatrix} 1 \\ 2 \end{pmatrix},\; e_2 \mapsto \begin{pmatrix} 3 \\ -1 \end{pmatrix}$$

**Beat 3: multiplying is just following the recipe.** Take v = (2, 1): two steps of e₁ and one step of e₂. The machine moved e₁ to (1, 2) and e₂ to (3, −1), so v goes to two lots of (1, 2) plus one lot of (3, −1), which is (5, 3).

$$Av = 2\begin{pmatrix} 1 \\ 2 \end{pmatrix} + 1\begin{pmatrix} 3 \\ -1 \end{pmatrix} = \begin{pmatrix} 5 \\ 3 \end{pmatrix}$$

**Beat 4: the other view, rows and dot products.** Row one, (1, 3) · (2, 1), gives 5. Row two, (2, −1) · (2, 1), gives 3. Columns tell you what the machine does to space; rows tell you how to compute it fast.

**Beat 5: order matters.** AB means do B first, then A, read right to left like a function, A(B(v)). Shear then rotate is not rotate then shear: socks then shoes, or shoes then socks.

**Beat 6: the determinant.** The unit square made by e₁ and e₂ becomes a parallelogram. Its signed area is the determinant. det = 2 means areas double. det = 0 means the plane is squashed onto a line, and information is gone for good.

$$\det\begin{pmatrix} a & b \\ c & d \end{pmatrix} = ad - bc$$

**Beat 7: why ML cares.** Every dense layer in a neural network is Wx + b. The weight matrix W moves your data into a new space where the next layer finds the pattern easier to see. Training is learning which machine to build. Next time: eigenvectors.

**Feynman gate check:** What do the columns of a matrix mean? Compute Av both ways. Why is AB not BA? What does det = 0 tell you?

## Worked exercises

**1. Pure stretch.** A = [[2, 0], [0, 3]], v = (1, 1). Find Av and describe the machine.

<details><summary>Solution</summary>

Av = (2, 3). e₁ is stretched 2× along x, e₂ 3× along y. A diagonal matrix stretches each axis on its own, with no turning.
</details>

**2. Rotation keeps length.** R = [[0, −1], [1, 0]]. Where do e₁ and e₂ land? Compute R(3, 1) and compare lengths.

<details><summary>Solution</summary>

e₁ → (0, 1), e₂ → (−1, 0): a quarter turn anticlockwise. R(3, 1) = (−1, 3). Both have length √10 ≈ 3.162.
</details>

**3. Build the machine.** Write the matrix that sends e₁ to (1, 2) and e₂ to (3, −1), then compute where (2, 1) goes using the column view.

<details><summary>Solution</summary>

A = [[1, 3], [2, −1]]. Av = 2·(1, 2) + 1·(3, −1) = (5, 3).
</details>

**4. Same answer, row view.** Recompute exercise 3 with dot products.

<details><summary>Solution</summary>

(1, 3)·(2, 1) = 5 and (2, −1)·(2, 1) = 3, so Av = (5, 3).
</details>

**5. Order matters.** S = [[1, 1], [0, 1]] (shear), R as in exercise 2. Compute RS and SR, and apply each to e₁.

<details><summary>Solution</summary>

RS = [[0, −1], [1, 1]] and SR = [[1, −1], [1, 0]]. RS e₁ = (0, 1); SR e₁ = (1, 1). So RS ≠ SR.
</details>

**6. Reading determinants.** Find det for the stretch in 1, S, R, and M = [[1, 2], [2, 4]]. Which destroys information?

<details><summary>Solution</summary>

Stretch 6, shear 1, rotation 1, M 0. M's columns point the same way, so the plane collapses onto a line and cannot be undone.
</details>

**7. A neural-network layer.** W = [[1, 0], [0, 1], [1, 1]], x = (2, −1), b = (0, 0, 1). Compute Wx + b and state the shapes.

<details><summary>Solution</summary>

Wx = (2, −1, 1); Wx + b = (2, −1, 2). W is 3×2, taking a 2-D input to a 3-D output whose third coordinate is the new feature x₁ + x₂.
</details>

## Code output

```
Av            : [5 3]
column view   : [5 3]
row view      : [5, 3]
R @ (3,1)     : [-1  3] | length kept: 3.162 3.162
RS (shear, then rotate):
 [[ 0 -1]
 [ 1  1]]
SR (rotate, then shear):
 [[ 1 -1]
 [ 1  0]]
det stretch : 6.0
det shear   : 1.0
det rotate  : 1.0
det squash  : 0.0
dense layer Wx + b: [ 2 -1  2] | shape (3, 2) x (2,) -> (3,)
```
