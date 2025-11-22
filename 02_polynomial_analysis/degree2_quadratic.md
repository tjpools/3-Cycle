# Degree 2: Quadratic Equations

## The Equation
$$ax^2 + bx + c = 0, \quad a \neq 0$$

## Solution: The Quadratic Formula
$$x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$$

This has been known since ancient times (Babylonians, Greeks).

## Galois Group

### Discriminant
The key invariant is the **discriminant**:
$$\Delta = b^2 - 4ac$$

### Two Cases

**Case 1**: $\Delta$ is a perfect square in $\mathbb{Q}$ (or the base field)
- Both roots are in the base field
- Galois group: $\{e\}$ (trivial)

**Case 2**: $\Delta$ is not a perfect square
- Roots form a quadratic extension $\mathbb{Q}(\sqrt{\Delta})$
- Galois group: $S_2 \cong \mathbb{Z}_2$

The Galois group $S_2$ has only two elements:
1. **Identity**: leaves roots alone
2. **Transposition**: $(1\ 2)$ swaps the two roots

## Contains 3-cycles?
**No.** The group $S_2$ has only two elements:
$$S_2 = \{e, (1\ 2)\}$$

A 3-cycle requires at least 3 elements to permute.

## Solvable?
**Yes.** $S_2 \cong \mathbb{Z}_2$ is cyclic, hence abelian, hence solvable.

**Composition series**:
$$1 \to S_2 \to 1$$

The only factor is $\mathbb{Z}_2$ (abelian).

## Solvable by Radicals?
**Yes.** The quadratic formula explicitly uses a square root:
$$\sqrt{b^2 - 4ac}$$

This is a radical of order 2.

### Radical Tower
$$\mathbb{Q} \subset \mathbb{Q}(\sqrt{\Delta})$$

This is a **radical extension** of degree 2.

## Example 1: Discriminant is a Square
$$x^2 - 5x + 6 = 0$$

**Discriminant**: $\Delta = 25 - 24 = 1 = 1^2$ (perfect square)

**Roots**: 
$$x = \frac{5 \pm 1}{2} = 3, 2$$

Both roots are rational!

**Galois group**: $\{e\}$ (trivial)

## Example 2: Discriminant is Not a Square
$$x^2 - 2 = 0$$

**Discriminant**: $\Delta = 0 - 4(1)(-2) = 8 = 2^2 \cdot 2$ (not a perfect square)

**Roots**: 
$$x = \pm \sqrt{2}$$

**Galois group**: $S_2 = \{e, (1\ 2)\}$ where $(1\ 2)$ sends $\sqrt{2} \leftrightarrow -\sqrt{2}$

This is the **complex conjugation** automorphism (in this context, sign change).

## Why Quadratics Are Always Solvable

### Galois Theory Reason
The Galois group is at most $S_2 \cong \mathbb{Z}_2$, which is abelian.

All abelian groups are solvable.

### Algebraic Reason
Completing the square always works:
$$ax^2 + bx + c = a\left(x + \frac{b}{2a}\right)^2 + \left(c - \frac{b^2}{4a}\right)$$

This reduces the problem to extracting a square root.

## Geometric Interpretation

The Galois group $S_2$ acts on the two roots:
- **Identity**: does nothing
- **Transposition**: reflects across the axis of symmetry $x = -\frac{b}{2a}$

This is the symmetry of a parabola!

## Historical Note

The quadratic formula was known in various forms by:
- **Babylonians** (~2000 BCE): geometric methods
- **Greek mathematicians**: Euclid's geometric algebra
- **Al-Khwarizmi** (9th century): algebraic methods
- **Renaissance mathematicians**: modern form

It was understood as solvable long before Galois theory formalized *why*.

## Comparison to Higher Degrees

| Property | Degree 2 | Degree 3 | Degree 5 |
|----------|----------|----------|----------|
| Max Galois group | $S_2$ | $S_3$ | $S_5$ |
| Contains 3-cycles? | **No** | **Yes** | **Yes** |
| Always solvable? | **Yes** | **Yes** | **No** |
| Galois group solvable? | Yes | Yes | No (for $A_5$) |

---

**Role of 3-cycles**: None. Quadratic equations require only transpositions (2-cycles).

**Next**: See `degree3_cubic.md` where 3-cycles first appear
