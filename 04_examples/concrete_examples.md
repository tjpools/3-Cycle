# Concrete Examples: 3-Cycles in Galois Theory

## Example 1: Computing with 3-Cycles in $S_3$

### The Group $S_3$
$S_3$ has 6 elements:
$$S_3 = \{e, (1\ 2), (1\ 3), (2\ 3), (1\ 2\ 3), (1\ 3\ 2)\}$$

### The Two 3-Cycles
$$\alpha = (1\ 2\ 3)$$
$$\beta = (1\ 3\ 2) = \alpha^{-1} = \alpha^2$$

### Multiplication Table for $\alpha$
| $\times$ | $\alpha$ | Result |
|----------|----------|--------|
| $\alpha$ | $\alpha$ | $\alpha^2 = (1\ 3\ 2)$ |
| $\alpha^2$ | $\alpha$ | $\alpha^3 = e$ |
| $(1\ 2)$ | $\alpha$ | $(1\ 2)(1\ 2\ 3) = (2\ 3)$ |
| $(1\ 3)$ | $\alpha$ | $(1\ 3)(1\ 2\ 3) = (1\ 2)$ |
| $(2\ 3)$ | $\alpha$ | $(2\ 3)(1\ 2\ 3) = (1\ 3)$ |

### The Subgroup $A_3$
$$A_3 = \langle \alpha \rangle = \{e, (1\ 2\ 3), (1\ 3\ 2)\} \cong \mathbb{Z}_3$$

**This is cyclic, hence abelian!**

## Example 2: Non-Commuting 3-Cycles in $A_5$

### Two Overlapping 3-Cycles
$$\sigma = (1\ 2\ 3)$$
$$\tau = (3\ 4\ 5)$$

### Composition (Right to Left)
$$\sigma \tau = (1\ 2\ 3)(3\ 4\ 5)$$

**Apply $\tau$ first**:
- $3 \to 5$
- $4 \to 3$  
- $5 \to 4$

**Then apply $\sigma$**:
- $1 \to 2$
- $2 \to 3 \to 3$ (already moved by $\tau$)
- $3 \to 5 \to 5$

Wait, let me trace this carefully:

**Starting configuration**: $1\ 2\ 3\ 4\ 5$

**After $(3\ 4\ 5)$**: $1\ 2\ 5\ 3\ 4$ (meaning: 1→1, 2→2, 3→5, 4→3, 5→4)

**After $(1\ 2\ 3)$ on that**: 
- 1 → 2
- 2 → 3  
- 3 → 1
- 4 → 4
- 5 → 5

Actually, let me use cycle notation properly:

$$(1\ 2\ 3)(3\ 4\ 5):$$
- $1 \xrightarrow{\tau} 1 \xrightarrow{\sigma} 2$
- $2 \xrightarrow{\tau} 2 \xrightarrow{\sigma} 3$  
- $3 \xrightarrow{\tau} 4 \xrightarrow{\sigma} 4$
- $4 \xrightarrow{\tau} 5 \xrightarrow{\sigma} 5$
- $5 \xrightarrow{\tau} 3 \xrightarrow{\sigma} 1$

So: $1 \to 2 \to 3 \to 4 \to 5 \to 1$

**Result**: $(1\ 2\ 3\ 4\ 5)$ ✓

### Reverse Order
$$\tau \sigma = (3\ 4\ 5)(1\ 2\ 3)$$

- $1 \xrightarrow{\sigma} 2 \xrightarrow{\tau} 2$
- $2 \xrightarrow{\sigma} 3 \xrightarrow{\tau} 4$
- $3 \xrightarrow{\sigma} 1 \xrightarrow{\tau} 1$  
- $4 \xrightarrow{\sigma} 4 \xrightarrow{\tau} 5$
- $5 \xrightarrow{\sigma} 5 \xrightarrow{\tau} 3$

So: $1 \to 2 \to 4 \to 5 \to 3 \to 1$, which is $1 \to 2$ then $2 \to 4$ then $4 \to 5$ then $5 \to 3$ then $3 \to 1$.

Rewrite in standard form: $(1\ 2\ 4\ 5\ 3) = (1\ 2\ 4\ 5\ 3)$ 

But let me double-check:
- 1 → 2
- 2 → 4  
- 4 → 5
- 5 → 3
- 3 → 1

**Result**: $(1\ 2\ 4\ 5\ 3)$ or equivalently $(1\ 2\ 4\ 5\ 3) = (1\ 2\ 4\ 5\ 3)$

Hmm, let me verify:  $(1\ 2\ 3\ 4\ 5)$ vs $(1\ 2\ 4\ 5\ 3)$

These are different! $(1\ 2\ 3\ 4\ 5)^2 \neq (1\ 2\ 4\ 5\ 3)^2$ in general.

Actually, $(1\ 2\ 4\ 5\ 3) = (1\ 2\ 4\ 5\ 3)$ is the same as saying $1\to 2\to 4\to 5\to 3\to 1$, which is correct.

**Conclusion**: $\sigma\tau \neq \tau\sigma$ ✓

**These 3-cycles don't commute!**

## Example 3: Solving $x^3 - 2 = 0$

### Roots
$$\alpha = \sqrt[3]{2}$$
$$\beta = \omega \sqrt[3]{2} \quad \text{where } \omega = e^{2\pi i/3} = -\frac{1}{2} + \frac{\sqrt{3}}{2}i$$
$$\gamma = \omega^2 \sqrt[3]{2} \quad \text{where } \omega^2 = e^{4\pi i/3} = -\frac{1}{2} - \frac{\sqrt{3}}{2}i$$

### Splitting Field
$$L = \mathbb{Q}(\alpha, \omega) = \mathbb{Q}(\sqrt[3]{2}, \omega)$$

### Galois Group
$$\text{Gal}(L/\mathbb{Q}) \cong S_3$$

**Automorphisms**:
1. **Identity**: $\alpha \mapsto \alpha, \omega \mapsto \omega$
2. **$\sigma$** (3-cycle): $\alpha \mapsto \beta \mapsto \gamma \mapsto \alpha, \omega \mapsto \omega$
3. **$\sigma^2$** (3-cycle inverse): $\alpha \mapsto \gamma \mapsto \beta \mapsto \alpha, \omega \mapsto \omega$
4. **$\tau$** (transposition): $\alpha \mapsto \alpha, \omega \mapsto \omega^2$ (complex conjugation)
5. **$\sigma\tau$**: $\alpha \mapsto \beta, \omega \mapsto \omega^2$
6. **$\sigma^2\tau$**: $\alpha \mapsto \gamma, \omega \mapsto \omega^2$

### The 3-Cycle Subgroup
$$A_3 = \langle \sigma \rangle = \{e, \sigma, \sigma^2\}$$

**Fixed field**: $L^{A_3} = \mathbb{Q}(\omega)$

The 3-cycle $\sigma$ cycles through the three cube roots but **fixes** $\omega$.

### Field Tower
$$\mathbb{Q} \subset \mathbb{Q}(\omega) \subset \mathbb{Q}(\omega, \sqrt[3]{2})$$

- First step: adjoin $\omega$ (quadratic extension)
- Second step: adjoin $\sqrt[3]{2}$ (cyclic cubic extension)

**Both steps are solvable!**

## Example 4: A Specific Quintic with $A_5$ Galois Group

### Polynomial
$$f(x) = x^5 - x - 1$$

### Properties
- **Irreducible** over $\mathbb{Q}$ (by Eisenstein or direct check)
- **Galois group**: $S_5$ (by computation or known result)
- **Not solvable by radicals**

### Why It Has Galois Group $S_5$
The discriminant is not a perfect square, so the Galois group contains odd permutations → full $S_5$.

### Roots
Cannot be expressed using radicals! Must use:
- Numerical approximation
- Special functions (elliptic functions, Bring radical)

**One real root**: $\approx 1.1673$

**Four complex roots**: Two pairs of complex conjugates

## Example 5: Pure Quintic (Solvable!)

### Polynomial
$$f(x) = x^5 - 2$$

### Roots
$$\sqrt[5]{2} \cdot \zeta_5^k, \quad k = 0, 1, 2, 3, 4$$

where $\zeta_5 = e^{2\pi i/5}$ is a primitive 5th root of unity.

### Galois Group
$$\text{Gal}(\mathbb{Q}(\sqrt[5]{2}, \zeta_5)/\mathbb{Q}) \cong F_{20}$$

This is the **Frobenius group** of order 20, which is **solvable**!

### Structure
$$1 \to \mathbb{Z}_5 \to F_{20} \to \mathbb{Z}_4 \to 1$$

- $\mathbb{Z}_5$: generated by $\alpha \mapsto \zeta_5 \alpha$ (action on $\sqrt[5]{2}$)
- $\mathbb{Z}_4$: action on $\zeta_5$ (Galois group of cyclotomic field)

**Both factors are abelian → solvable!**

### Radical Tower
$$\mathbb{Q} \subset \mathbb{Q}(\zeta_5) \subset \mathbb{Q}(\zeta_5, \sqrt[5]{2})$$

**Solution**:
$$x = \sqrt[5]{2} \cdot e^{2\pi i k/5} \quad \text{for } k = 0, 1, 2, 3, 4$$

## Example 6: Quartic with $A_4$ Galois Group

### Polynomial  
$$f(x) = x^4 - 2x^2 - 8x - 3$$

### Galois Group
$A_4$ (order 12)

### Structure
$$1 \to V_4 \to A_4 \to \mathbb{Z}_3 \to 1$$

- $V_4$: Klein four-group (three double transpositions)
- $\mathbb{Z}_3$: quotient (corresponds to 3-cycles!)

### Solvable Series
The 3-cycles in $A_4$ generate a quotient $A_4/V_4 \cong \mathbb{Z}_3$.

This **cyclic 3-cycle quotient** makes the quartic solvable.

### Resolvent Cubic
The quartic's resolvent cubic has Galois group $\mathbb{Z}_3$ (related to the 3-cycle quotient).

Solving this cubic is key to Ferrari's method!

## Example 7: Commutator of 3-Cycles

### In $A_5$
$$\sigma = (1\ 2\ 3), \quad \tau = (3\ 4\ 5)$$

**Commutator**:
$$[\sigma, \tau] = \sigma \tau \sigma^{-1} \tau^{-1}$$

### Compute Step by Step
- $\tau^{-1} = (3\ 5\ 4)$
- $\sigma^{-1} = (1\ 3\ 2)$
- $\sigma\tau = (1\ 2\ 3\ 4\ 5)$ (computed earlier)
- $\tau^{-1}\sigma^{-1} = (3\ 5\ 4)(1\ 3\ 2) = ?$

Let me compute $(3\ 5\ 4)(1\ 3\ 2)$:
- $1 \xrightarrow{(1\ 3\ 2)} 3 \xrightarrow{(3\ 5\ 4)} 5$
- $2 \xrightarrow{(1\ 3\ 2)} 1 \xrightarrow{(3\ 5\ 4)} 1$
- $3 \xrightarrow{(1\ 3\ 2)} 2 \xrightarrow{(3\ 5\ 4)} 2$
- $4 \xrightarrow{(1\ 3\ 2)} 4 \xrightarrow{(3\ 5\ 4)} 3$
- $5 \xrightarrow{(1\ 3\ 2)} 5 \xrightarrow{(3\ 5\ 4)} 4$

So: $1\to 5, 2\to 1, 3\to 2, 4\to 3, 5\to 4$, which is the 5-cycle $(1\ 5\ 4\ 3\ 2)$.

Now compute:
$$[\sigma, \tau] = (1\ 2\ 3\ 4\ 5)(1\ 5\ 4\ 3\ 2)^{-1} = (1\ 2\ 3\ 4\ 5)(1\ 2\ 3\ 4\ 5) = ?$$

Wait, $(1\ 5\ 4\ 3\ 2)^{-1} = (1\ 2\ 3\ 4\ 5)$, so:
$$[\sigma, \tau] = (1\ 2\ 3\ 4\ 5)(1\ 2\ 3\ 4\ 5) = (1\ 3\ 5\ 2\ 4)$$

**The commutator is a 5-cycle!**

This shows that commutators of 3-cycles can produce non-trivial elements in $A_5$.

## Summary of Examples

| Example | Polynomial | Galois Group | Contains 3-cycles? | Solvable? |
|---------|------------|--------------|-------------------|-----------|
| 1 | $S_3$ structure | $S_3$ | Yes ($A_3$) | Yes |
| 2 | 3-cycles in $A_5$ | $A_5$ | Yes | No |
| 3 | $x^3 - 2$ | $S_3$ | Yes | Yes |
| 4 | $x^5 - x - 1$ | $S_5$ | Yes | No |
| 5 | $x^5 - 2$ | $F_{20}$ | No (solvable structure) | Yes |
| 6 | Quartic | $A_4$ | Yes | Yes (via $V_4$) |
| 7 | Commutator | $A_5$ | Yes (produces 5-cycle) | No |

**Pattern**: 3-cycles are present throughout, but their **commutativity** (or lack thereof) determines solvability.

---

**See `computations.py` for executable Python code implementing these examples!**
