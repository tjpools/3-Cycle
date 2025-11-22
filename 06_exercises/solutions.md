# Solutions to Selected Exercises

*Detailed solutions for key exercises from problems.md*

---

## Section 1: Basic Permutation Calculations

### Solution 1.1: Computing with 3-Cycles

**a) $(1\ 2\ 3)(3\ 4\ 5)$**

Apply right to left:
- $1 \xrightarrow{(3\ 4\ 5)} 1 \xrightarrow{(1\ 2\ 3)} 2$
- $2 \xrightarrow{(3\ 4\ 5)} 2 \xrightarrow{(1\ 2\ 3)} 3$
- $3 \xrightarrow{(3\ 4\ 5)} 4 \xrightarrow{(1\ 2\ 3)} 4$
- $4 \xrightarrow{(3\ 4\ 5)} 5 \xrightarrow{(1\ 2\ 3)} 5$
- $5 \xrightarrow{(3\ 4\ 5)} 3 \xrightarrow{(1\ 2\ 3)} 1$

Result: $1 \to 2 \to 3 \to 4 \to 5 \to 1$, which is the **5-cycle** $(1\ 2\ 3\ 4\ 5)$.

**b) $(3\ 4\ 5)(1\ 2\ 3)$**

- $1 \xrightarrow{(1\ 2\ 3)} 2 \xrightarrow{(3\ 4\ 5)} 2$
- $2 \xrightarrow{(1\ 2\ 3)} 3 \xrightarrow{(3\ 4\ 5)} 4$
- $3 \xrightarrow{(1\ 2\ 3)} 1 \xrightarrow{(3\ 4\ 5)} 1$
- $4 \xrightarrow{(1\ 2\ 3)} 4 \xrightarrow{(3\ 4\ 5)} 5$
- $5 \xrightarrow{(1\ 2\ 3)} 5 \xrightarrow{(3\ 4\ 5)} 3$

Result: $1 \to 2 \to 4 \to 5 \to 3 \to 1$, which is the **5-cycle** $(1\ 2\ 4\ 5\ 3)$.

**c) Non-commutativity**

$(1\ 2\ 3\ 4\ 5) \neq (1\ 2\ 4\ 5\ 3)$

These are different permutations! For example:
- First sends $3 \to 4$
- Second sends $3 \to 1$

**d) Order**

Both are 5-cycles, so both have **order 5**.

**Key insight**: Two 3-cycles with overlapping elements produce a 5-cycle and don't commute!

---

### Solution 1.4: Counting 3-Cycles

**Formula**: The number of 3-cycles in $S_n$ is:
$$\frac{n(n-1)(n-2)}{3}$$

**Reasoning**:
- Choose first element: $n$ ways
- Choose second element: $n-1$ ways
- Choose third element: $n-2$ ways
- Total ordered triples: $n(n-1)(n-2)$
- But $(abc) = (bca) = (cab)$, so divide by 3

**Answers**:
- a) $S_3$: $\frac{3 \cdot 2 \cdot 1}{3} = 2$
- b) $S_4$: $\frac{4 \cdot 3 \cdot 2}{3} = 8$
- c) $S_5$: $\frac{5 \cdot 4 \cdot 3}{3} = 20$
- d) $S_n$: $\frac{n(n-1)(n-2)}{3}$

---

## Section 2: Group Structure

### Solution 2.1: Subgroups of $S_3$

**a) Elements of $S_3$**:
1. $e$ (identity)
2. $(1\ 2)$
3. $(1\ 3)$
4. $(2\ 3)$
5. $(1\ 2\ 3)$
6. $(1\ 3\ 2) = (1\ 2\ 3)^2$

**b) Elements of $A_3$** (even permutations):
- $e$ (0 transpositions)
- $(1\ 2\ 3)$ (2 transpositions: $(1\ 2)(2\ 3)$)
- $(1\ 3\ 2)$ (2 transpositions: $(1\ 3)(3\ 2)$)

**c) $A_3$ is cyclic**:
$$A_3 = \langle (1\ 2\ 3) \rangle = \{e, (1\ 2\ 3), (1\ 2\ 3)^2\}$$

Since $(1\ 2\ 3)^3 = e$, we have $A_3 \cong \mathbb{Z}_3$.

**d) All subgroups of $S_3$**:
1. $\{e\}$ (order 1)
2. $\langle (1\ 2) \rangle = \{e, (1\ 2)\}$ (order 2)
3. $\langle (1\ 3) \rangle = \{e, (1\ 3)\}$ (order 2)
4. $\langle (2\ 3) \rangle = \{e, (2\ 3)\}$ (order 2)
5. $A_3 = \langle (1\ 2\ 3) \rangle$ (order 3) — **This is the 3-cycle subgroup!**
6. $S_3$ (order 6)

---

### Solution 2.2: Klein Four-Group in $A_4$

**a) Elements of $V_4$**:
$$V_4 = \{e, (1\ 2)(3\ 4), (1\ 3)(2\ 4), (1\ 4)(2\ 3)\}$$

**b) $V_4$ is abelian**:

Multiplication table:
|  | $e$ | $(12)(34)$ | $(13)(24)$ | $(14)(23)$ |
|--|-----|------------|------------|------------|
| $e$ | $e$ | $(12)(34)$ | $(13)(24)$ | $(14)(23)$ |
| $(12)(34)$ | $(12)(34)$ | $e$ | $(14)(23)$ | $(13)(24)$ |
| $(13)(24)$ | $(13)(24)$ | $(14)(23)$ | $e$ | $(12)(34)$ |
| $(14)(23)$ | $(14)(23)$ | $(13)(24)$ | $(12)(34)$ | $e$ |

The table is symmetric → abelian! In fact, $V_4 \cong \mathbb{Z}_2 \times \mathbb{Z}_2$.

**c) $V_4$ is normal in $A_4$**:

Need to show $\sigma V_4 \sigma^{-1} = V_4$ for all $\sigma \in A_4$.

Key fact: Each element of $V_4$ is a product of two disjoint transpositions. When conjugated by any permutation in $A_4$, the cycle structure is preserved, so the result stays in $V_4$.

Alternatively: $V_4$ is the unique subgroup of $A_4$ of order 4, so it must be normal (by counting argument).

**d) Quotient $A_4/V_4$**:

$$|A_4/V_4| = \frac{|A_4|}{|V_4|} = \frac{12}{4} = 3$$

Since the quotient has prime order, it must be cyclic:
$$A_4/V_4 \cong \mathbb{Z}_3$$

**Connection to 3-cycles**: The cosets correspond to the three classes of 3-cycles!

---

## Section 3: Galois Theory Applications

### Solution 3.1: Cubic Equation $x^3 - 2$

**a) Three roots**:
$$\alpha_1 = \sqrt[3]{2}$$
$$\alpha_2 = \omega \sqrt[3]{2} \quad \text{where } \omega = e^{2\pi i/3}$$
$$\alpha_3 = \omega^2 \sqrt[3]{2}$$

**b) Splitting field**:
$$L = \mathbb{Q}(\sqrt[3]{2}, \omega)$$

This is the smallest field containing all three roots.

**c) Degree of extension**:
$$[\mathbb{Q}(\sqrt[3]{2}) : \mathbb{Q}] = 3$$ (minimal polynomial is $x^3 - 2$)
$$[\mathbb{Q}(\omega) : \mathbb{Q}] = 2$$ (minimal polynomial is $x^2 + x + 1$)

Since $\sqrt[3]{2} \in \mathbb{R}$ and $\omega \notin \mathbb{R}$, the extensions are independent:
$$[L : \mathbb{Q}] = 3 \times 2 = 6$$

By Galois theory: $|\text{Gal}(L/\mathbb{Q})| = [L : \mathbb{Q}] = 6$.

**d) Galois group**:
$$\text{Gal}(L/\mathbb{Q}) \cong S_3$$

**Automorphisms**:
- $\sigma$: maps $\sqrt[3]{2}$ to the three roots cyclically, fixes $\omega$ (3-cycle)
- $\tau$: complex conjugation (fixes $\sqrt[3]{2}$, swaps $\omega \leftrightarrow \omega^2$) (transposition)

These generate all of $S_3$.

**e) Intermediate field for $A_3$**:

$A_3 = \langle \sigma \rangle$ consists of rotations of the three roots.

**Fixed field**: $L^{A_3} = \mathbb{Q}(\omega)$

The 3-cycle $\sigma$ fixes $\omega$ while rotating the cube roots.

$$\mathbb{Q} \subset \mathbb{Q}(\omega) \subset \mathbb{Q}(\omega, \sqrt[3]{2})$$

---

## Section 4: Why $A_5$ is Special

### Solution 4.1: Simplicity of $A_5$

**a) Conjugacy class sizes in $A_5$**:

| Representative | Cycle Type | Size |
|---------------|------------|------|
| $e$ | Identity | 1 |
| $(1\ 2\ 3)$ | 3-cycle | 20 |
| $(1\ 2)(3\ 4)$ | Double transposition | 15 |
| $(1\ 2\ 3\ 4\ 5)$ | 5-cycle (type 1) | 12 |
| $(1\ 2\ 3\ 5\ 4)$ | 5-cycle (type 2) | 12 |

Total: $1 + 20 + 15 + 12 + 12 = 60$ ✓

**b) Divisors of 60**:
$$1, 2, 3, 4, 5, 6, 10, 12, 15, 20, 30, 60$$

**c) Checking sums**:

Normal subgroups must be unions of conjugacy classes (including identity).
The size must divide 60.

Possible sums including 1:
- $1$ → order 1 ✓ (trivial)
- $1 + 20 = 21$ (not a divisor) ✗
- $1 + 15 = 16$ (not a divisor) ✗
- $1 + 12 = 13$ (not a divisor) ✗
- $1 + 20 + 15 = 36$ (not a divisor) ✗
- $1 + 20 + 12 = 33$ (not a divisor) ✗
- ... (all other combinations fail)
- $1 + 20 + 15 + 12 + 12 = 60$ ✓ ($A_5$ itself)

**d) Conclusion**:

No normal subgroups exist except $\{e\}$ and $A_5$.

**Therefore, $A_5$ is simple.**

---

### Solution 4.2: Solvability

**a) Derived series for $A_3$**:
$$A_3 \supset \{e\}$$

Since $A_3 \cong \mathbb{Z}_3$ is abelian, $A_3' = \{e\}$.

**Solvable** ✓ (terminates at identity)

**b) Derived series for $A_4$**:
$$A_4 \supset V_4 \supset \{e\}$$

Check:
- $A_4' \subseteq V_4$ (commutators of $A_4$ elements land in $V_4$)
- $V_4' = \{e\}$ (V_4 is abelian)

**Solvable** ✓ (terminates at identity)

**c) Derived series for $A_5$**:
$$A_5 \supset A_5' \supset \cdots$$

But $A_5' = A_5$! 

Why? Every 3-cycle is a commutator in $A_5$, and 3-cycles generate $A_5$.

So: $A_5 = A_5^{(0)} = A_5^{(1)} = A_5^{(2)} = \cdots$

**Never reaches $\{e\}$!**

**d) $A_5$ is not solvable**:

The derived series never terminates. This is because:
1. 3-cycles generate $A_5$
2. Every 3-cycle is a commutator
3. Therefore $A_5' = A_5$
4. No way to "simplify" the group

**This is the heart of quintic unsolvability!**

---

## Challenge Problems

### Solution to Challenge 1: Minimal Generating Set

**Claim**: $A_5 = \langle (1\ 2\ 3), (3\ 4\ 5) \rangle$

**Proof strategy**:
1. Show these elements generate 3-cycles on all triples
2. Show 3-cycles generate all of $A_5$

**Step 1**: Let $\sigma = (1\ 2\ 3)$ and $\tau = (3\ 4\ 5)$.

We have:
- $\sigma\tau = (1\ 2\ 3\ 4\ 5)$ (5-cycle)
- This gives access to all 5 elements

**Step 2**: Conjugating $\sigma$ by various elements:
- $\sigma\tau\sigma^{-1}\tau^{-1}$ is a 5-cycle (commutator)
- Can produce 3-cycles on any three elements by appropriate conjugations

**Step 3**: Since any element of $A_5$ is a product of 3-cycles, and we can generate all 3-cycles, we generate all of $A_5$.

**Detailed verification**: Use computer algebra or manually show:
- Generate several more elements
- Show closure under composition
- Count elements until you reach 60

**Conclusion**: Two overlapping 3-cycles suffice to generate all 60 elements of $A_5$!

---

## Key Insights from Solutions

1. **3-cycles don't always commute**: This non-commutativity is crucial
2. **$A_3$ is special**: It's the only alternating group that's abelian and contains 3-cycles
3. **$V_4$ saves $A_4$**: The normal subgroup $V_4$ makes $A_4$ solvable despite having 3-cycles
4. **$A_5$ has no escape**: No normal subgroups means no solvability
5. **Galois correspondence**: Group structure directly translates to field extensions

---

*For more solutions, work through the problems with the computational tools in `computations.py`!*
