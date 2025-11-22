# Exercises: Understanding 3-Cycles and Galois Theory

## Section 1: Basic Permutation Calculations

### Exercise 1.1: Computing with 3-Cycles
Compute the following products of permutations in $S_5$:

a) $(1\ 2\ 3)(3\ 4\ 5)$

b) $(3\ 4\ 5)(1\ 2\ 3)$

c) Show that these two products are different (non-commutative)

d) What is the order of each result?

### Exercise 1.2: Inverse and Powers
Let $\sigma = (2\ 5\ 3)$ in $S_5$.

a) Compute $\sigma^{-1}$

b) Compute $\sigma^2$ and $\sigma^3$

c) Verify that $\sigma^3 = e$ (identity)

d) Express $\sigma^{-1}$ as a power of $\sigma$

### Exercise 1.3: Sign of Permutations
Determine the sign (even or odd) of each permutation:

a) $(1\ 2\ 3)$

b) $(1\ 2)(3\ 4)$

c) $(1\ 2\ 3)(4\ 5)$

d) $(1\ 2\ 3)(2\ 3\ 4)$

### Exercise 1.4: Counting 3-Cycles
How many 3-cycles are there in:

a) $S_3$?

b) $S_4$?

c) $S_5$?

d) $S_n$ (general formula)?

## Section 2: Group Structure

### Exercise 2.1: Subgroups of $S_3$
a) List all six elements of $S_3$

b) Identify which elements are in $A_3$ (even permutations)

c) Show that $A_3$ is a cyclic group

d) Find all subgroups of $S_3$

### Exercise 2.2: Klein Four-Group in $A_4$
a) List all elements of the Klein four-group $V_4 \subset A_4$

b) Show that $V_4$ is abelian

c) Show that $V_4$ is normal in $A_4$

d) What is the quotient group $A_4 / V_4$?

### Exercise 2.3: Conjugacy Classes
a) Find all conjugacy classes in $S_3$

b) Find all conjugacy classes in $A_5$

c) Show that all 3-cycles in $A_5$ are conjugate to each other

d) Why does this matter for showing $A_5$ is simple?

### Exercise 2.4: Commutators
Let $\sigma = (1\ 2\ 3)$ and $\tau = (2\ 3\ 4)$ in $A_5$.

a) Compute the commutator $[\sigma, \tau] = \sigma \tau \sigma^{-1} \tau^{-1}$

b) Is the result a 3-cycle?

c) What does this tell you about $A_5' = [A_5, A_5]$ (the derived subgroup)?

## Section 3: Galois Theory Applications

### Exercise 3.1: Cubic Equation
Consider $f(x) = x^3 - 2$ over $\mathbb{Q}$.

a) Write down the three roots (in terms of $\sqrt[3]{2}$ and $\omega = e^{2\pi i/3}$)

b) What is the splitting field $L$?

c) Show that $[\text{Gal}(L/\mathbb{Q})| = 6$

d) Identify the Galois group (isomorphic to which group?)

e) Find the intermediate field corresponding to $A_3$

### Exercise 3.2: Discriminant
For a cubic $f(x) = x^3 + px + q$, the discriminant is $\Delta = -4p^3 - 27q^2$.

a) Compute $\Delta$ for $f(x) = x^3 - 3x + 1$

b) Is $\Delta$ a perfect square in $\mathbb{Q}$?

c) What does this tell you about the Galois group?

d) If the Galois group is $A_3$, what can you say about the roots?

### Exercise 3.3: Quartic Resolvent
A quartic $y^4 + py^2 + qy + r = 0$ has resolvent cubic:
$$z^3 - 2pz^2 + (p^2 - 4r)z + q^2 = 0$$

a) Why is the resolvent cubic important for solving the quartic?

b) What is the Galois group of the resolvent?

c) How does this relate to 3-cycles in $A_4$?

### Exercise 3.4: Solvability
For each polynomial, determine if it is solvable by radicals and explain why:

a) $x^2 - 2$

b) $x^3 - 2$

c) $x^4 - 2$

d) $x^5 - 2$

e) $x^5 - x - 1$

## Section 4: Why $A_5$ is Special

### Exercise 4.1: Simplicity of $A_5$
a) List the sizes of all conjugacy classes in $A_5$

b) List all divisors of 60

c) Show that no sum of conjugacy class sizes (including {e}) equals a divisor of 60, except 1 and 60

d) Conclude that $A_5$ is simple

### Exercise 4.2: Solvability
a) Write the derived series for $A_3$

b) Write the derived series for $A_4$ (hint: use $V_4$)

c) Attempt to write a derived series for $A_5$ - where does it fail?

d) Explain why $A_5$ is not solvable

### Exercise 4.3: Generation by 3-Cycles
a) Show that $(1\ 2\ 3)$ and $(3\ 4\ 5)$ generate more than just 3-cycles

b) Prove that these two elements generate all of $A_5$ (or at least show they generate many elements)

c) Why is this important for understanding quintic unsolvability?

## Section 5: Advanced Problems

### Exercise 5.1: Casus Irreducibilis
Consider $f(x) = x^3 - 3x + 1$ over $\mathbb{R}$.

a) Show that all three roots are real (compute discriminant)

b) Try to express the roots using Cardano's formula

c) Observe that the formula involves complex numbers despite real roots

d) Explain why this is unavoidable (casus irreducibilis)

### Exercise 5.2: Outer Automorphism of $S_6$
Research and explain:

a) What is an outer automorphism?

b) Why does $S_6$ have a non-trivial outer automorphism?

c) How does this relate to the exceptional behavior of degree 6 polynomials?

d) Connection to duads and Steiner systems

### Exercise 5.3: Bring Radical
a) What is the Bring-Jerrard form of a quintic?

b) Define the Bring radical $BR(a)$

c) Why doesn't this constitute "solving by radicals" in the classical sense?

d) What other methods exist for solving specific quintics?

### Exercise 5.4: Icosahedral Symmetry
a) Research the relationship between $A_5$ and the icosahedron

b) How many rotational symmetries does an icosahedron have?

c) Match the conjugacy classes of $A_5$ to geometric rotations

d) What does the simplicity of $A_5$ say about icosahedral symmetry?

## Section 6: Computational Exercises

### Exercise 6.1: Programming
Using the Python code in `computations.py`:

a) Modify the code to generate all elements of $S_4$

b) Count how many 3-cycles are in $A_4$

c) Verify computationally that $A_4$ has exactly 12 elements

d) Find all subgroups of order 3 in $A_4$

### Exercise 6.2: Cayley Graphs
Using `cayley_graphs.py`:

a) Generate a Cayley graph for $A_3$ with generator $(1\ 2\ 3)$

b) Explain why this graph is a triangle

c) What would the Cayley graph of $\mathbb{Z}_3$ look like?

d) Are they isomorphic as graphs? As groups?

### Exercise 6.3: Numerical Roots
a) Use Python/NumPy to find numerical approximations to roots of $x^5 - x - 1 = 0$

b) How many real roots? How many complex?

c) Plot the roots in the complex plane

d) Can you see any symmetry?

## Section 7: Conceptual Questions

### Exercise 7.1: Historical Significance
Write short essays (1-2 paragraphs) on:

a) Why was the discovery of quintic unsolvability revolutionary?

b) How did Galois' work create modern abstract algebra?

c) The connection to impossibility proofs in mathematics

### Exercise 7.2: The 3-Cycle's Role
Explain in your own words:

a) Why the 3-cycle is called the "atom of non-solvability"

b) How 3-cycles in $A_3$ differ from 3-cycles in $A_5$

c) The relationship between commutativity and solvability

### Exercise 7.3: Beyond Polynomials
Research and explain:

a) How Galois theory applies to field extensions beyond polynomial roots

b) The classification of finite simple groups

c) Applications of group theory in modern mathematics and physics

---

## Challenge Problems

### Challenge 1: Minimal Generating Set
Prove that $A_5 = \langle (1\ 2\ 3), (3\ 4\ 5) \rangle$

Show that these two 3-cycles generate all 60 elements of $A_5$.

### Challenge 2: Double Transpositions
Prove that the set of all double transpositions (products of two disjoint transpositions) in $A_n$ for $n \geq 4$ does NOT form a normal subgroup, except when $n = 4$ (where they form $V_4$).

### Challenge 3: Galois Connection
For a Galois extension $L/K$ with group $G$:

a) Prove that normal subgroups correspond to Galois intermediate extensions

b) Prove that abelian quotients correspond to abelian extensions

c) Connect this to radical towers and solvability

### Challenge 4: Simplicity Criterion
Develop a criterion for when $A_n$ is simple based on conjugacy class sizes and divisors of $|A_n| = n!/2$.

Verify your criterion for $n = 3, 4, 5, 6$.

---

**See `solutions.md` for detailed solutions to selected exercises!**
