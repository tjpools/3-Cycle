# Degree 4: Quartic Equations

## The Equation
$$ax^4 + bx^3 + cx^2 + dx + e = 0, \quad a \neq 0$$

## Solution: Ferrari's Formula

The quartic is solvable by radicals using **Ferrari's method** (discovered 1540, published by Cardano in 1545).

### Key Idea: Reduce to Cubic
The brilliant insight is to reduce the quartic to a **resolvent cubic**, which we already know how to solve!

### Method Outline
1. Reduce to **depressed quartic**: $y^4 + py^2 + qy + r = 0$ (no $y^3$ term)
2. Complete the square cleverly: $(y^2 + \alpha)^2 = \beta y^2 + \gamma y + \delta$
3. Choose $\alpha$ so right side is a perfect square: solve a **cubic** (the resolvent)
4. Extract square roots twice

## Galois Group

The Galois group of a quartic is a subgroup of $S_4$ (order 24).

### Possible Galois Groups (12 possibilities!)

Common ones:
1. **Trivial** $\{e\}$: all roots rational
2. **$\mathbb{Z}_2$**: one quadratic factor
3. **$\mathbb{Z}_4$**: cyclic group
4. **Klein four-group** $V_4 \cong \mathbb{Z}_2 \times \mathbb{Z}_2$: biquadratic
5. **$D_4$**: dihedral group (symmetries of square), order 8
6. **$A_4$**: alternating group, order 12
7. **$S_4$**: symmetric group, order 24

### The Resolvent Cubic
For a depressed quartic $y^4 + py^2 + qy + r = 0$, the **resolvent cubic** is:
$$z^3 - 2pz^2 + (p^2 - 4r)z + q^2 = 0$$

The roots of this cubic determine the factorization of the quartic!

## Contains 3-cycles?

**Yes!** Groups like $A_4$ and $S_4$ contain 3-cycles.

### 3-Cycles in $A_4$
$A_4$ has **eight 3-cycles**:
$$(1\ 2\ 3), (1\ 3\ 2), (1\ 2\ 4), (1\ 4\ 2), (1\ 3\ 4), (1\ 4\ 3), (2\ 3\ 4), (2\ 4\ 3)$$

### Structure of $A_4$
$$|A_4| = 12$$

**Elements**:
- 1 identity
- 8 three-cycles
- 3 products of disjoint transpositions: $(1\ 2)(3\ 4), (1\ 3)(2\ 4), (1\ 4)(2\ 3)$

The three double transpositions form the **Klein four-group** $V_4 \triangleleft A_4$ (normal!).

### 3-Cycles in $S_4$
$S_4$ contains all 3-cycles from $A_4$ (they're all even permutations).

## Solvable?

**Yes, always.** All subgroups of $S_4$ are solvable.

### Why $A_4$ is Solvable
$$1 \to V_4 \to A_4 \to \mathbb{Z}_3 \to 1$$

- $V_4 \cong \mathbb{Z}_2 \times \mathbb{Z}_2$ is abelian
- $A_4 / V_4 \cong \mathbb{Z}_3$ is abelian

**Both factors are abelian, so $A_4$ is solvable!**

### Why $S_4$ is Solvable
$$1 \to V_4 \to A_4 \to S_4 / A_4 \to 1$$

We can build a solvable series:
$$1 \triangleleft V_4 \triangleleft A_4 \triangleleft S_4$$

with quotients:
- $V_4 / \{e\} \cong V_4$ (abelian)
- $A_4 / V_4 \cong \mathbb{Z}_3$ (abelian)
- $S_4 / A_4 \cong \mathbb{Z}_2$ (abelian)

**All abelian, so $S_4$ is solvable!**

## Solvable by Radicals?

**Yes.** Ferrari's method shows this explicitly.

### Radical Tower
The solution involves:
1. Solving the resolvent cubic (uses $\sqrt{}$ and $\sqrt[3]{}$)
2. Two additional square roots

Maximum radical depth: **square root of cube root of square root**

## Example 1: Biquadratic Quartic

$$x^4 - 5x^2 + 6 = 0$$

This factors as:
$$(x^2 - 2)(x^2 - 3) = 0$$

**Roots**: $\pm\sqrt{2}, \pm\sqrt{3}$

**Galois group**: $V_4 = \{e, (1\ 2)(3\ 4), (1\ 3)(2\ 4), (1\ 4)(2\ 3)\}$

This is the **Klein four-group** (no 3-cycles!).

## Example 2: Full $A_4$ as Galois Group

$$x^4 - 2x^2 - 8x - 3 = 0$$

**Galois group**: $A_4$ (order 12)

This contains **eight 3-cycles**!

## Example 3: Full $S_4$ as Galois Group

$$x^4 - x - 1 = 0$$

**Galois group**: $S_4$ (order 24)

Contains all 3-cycles from $A_4$.

## Why Quartics Are Solvable Despite 3-Cycles

**Key insight**: Even though $A_4$ and $S_4$ contain many 3-cycles, they are still **solvable**.

This is because $A_4$ has a **normal subgroup** $V_4$:
$$A_4 / V_4 \cong \mathbb{Z}_3$$

The quotient is cyclic (abelian), and $V_4$ itself is abelian.

**Compare to $A_5$**:
- $A_5$ has **no nontrivial normal subgroups** (it's simple)
- Cannot be broken down into abelian factors
- **Not solvable**

## Structure of $A_4$

$A_4$ is the group of **rotational symmetries of a regular tetrahedron**.

### Subgroups
1. $\{e\}$: trivial
2. Four cyclic subgroups of order 3: $\langle (i\ j\ k) \rangle$ (one for each face)
3. Three cyclic subgroups of order 2: $\langle (i\ j)(k\ \ell) \rangle$
4. **$V_4$**: Klein four-group (normal!), order 4
5. $A_4$: whole group, order 12

### The Special Role of $V_4$
$$V_4 = \{e, (1\ 2)(3\ 4), (1\ 3)(2\ 4), (1\ 4)(2\ 3)\}$$

This is the **only nontrivial normal subgroup** of $A_4$.

**Crucial fact**: $V_4$ is abelian, and $A_4/V_4$ is abelian.

## The Pattern Emerging

| Degree | Alternating Group | Normal Subgroup? | Solvable? |
|--------|-------------------|------------------|-----------|
| 3 | $A_3 \cong \mathbb{Z}_3$ | Itself (abelian) | Yes ✓ |
| 4 | $A_4$ | $V_4$ (abelian) | Yes ✓ |
| 5 | $A_5$ | **None!** | **No** ✗ |

**The pattern breaks at degree 5!**

## Geometric Interpretation

For $x^4 - 2 = 0$, the four roots are $\sqrt[4]{2} \cdot \{1, i, -1, -i\}$.

They form a **square** in the complex plane!

- The 3-cycles rotate the square by 90° around non-adjacent vertices
- The Klein four-group represents 180° rotations

## Ferrari's Ingenious Trick

### Complete the Square with a Parameter
Starting with $y^4 + py^2 + qy + r = 0$, write:
$$(y^2 + \frac{p}{2})^2 = \frac{p^2}{4} - py^2 - qy - r$$

Add $\alpha y^2 + \alpha \frac{p}{2} + \beta$ to both sides:
$$(y^2 + \frac{p}{2} + \alpha)^2 = (\frac{p^2}{4} + \alpha \frac{p}{2} + \beta) + (\alpha - p)y^2 + (-q)y - r$$

**Choose $\alpha, \beta$** so the right side is a perfect square!

This requires solving the **resolvent cubic** in $\alpha$.

## Historical Note

**1540**: Lodovico Ferrari discovers quartic formula (as Cardano's student)
**1545**: Cardano publishes both cubic and quartic formulas in *Ars Magna*
**1824**: Abel proves no general formula exists for quintic
**1832**: Galois explains *why* using group theory

The quartic is the **last degree** for which a radical formula exists!

## Summary Table

| Property | Value |
|----------|-------|
| Degree | 4 |
| Max Galois group | $S_4$ (order 24) |
| Common Galois groups | $V_4$, $D_4$, $A_4$, $S_4$ |
| Contains 3-cycles? | **Yes** (8 in $A_4$, 8 in $S_4$) |
| Solvable? | **Yes** (always!) |
| $A_4$ abelian? | **No** (but has abelian normal $V_4$) |
| $A_4$ simple? | **No** ($V_4 \triangleleft A_4$) |

---

**Role of 3-cycles**: Present in $A_4$ and $S_4$, but these groups remain solvable because $A_4$ has a normal abelian subgroup $V_4$. The 3-cycles can be "controlled" via this normal subgroup.

**Critical next step**: See `degree5_quintic.md` where $A_5$ has **no normal subgroups** and solvability fails!
