"""
3-Cycles in Galois Theory: Computational Examples
Python implementations for exploring symmetric groups, 3-cycles, and Galois theory
"""

from itertools import permutations, combinations
from typing import List, Tuple, Dict, Set
import numpy as np


class Permutation:
    """Represents a permutation as a cycle structure"""
    
    def __init__(self, n: int, mapping: Dict[int, int] = None):
        """
        Initialize a permutation on n elements.
        mapping: dict {i: j} means i maps to j
        """
        self.n = n
        if mapping is None:
            # Identity permutation
            self.mapping = {i: i for i in range(1, n + 1)}
        else:
            self.mapping = mapping
    
    @classmethod
    def from_cycle(cls, n: int, cycle: Tuple[int, ...]):
        """Create a permutation from a single cycle"""
        mapping = {i: i for i in range(1, n + 1)}
        if len(cycle) > 1:
            for i in range(len(cycle)):
                mapping[cycle[i]] = cycle[(i + 1) % len(cycle)]
        return cls(n, mapping)
    
    @classmethod
    def from_cycles(cls, n: int, cycles: List[Tuple[int, ...]]):
        """Create a permutation from multiple disjoint cycles"""
        mapping = {i: i for i in range(1, n + 1)}
        for cycle in cycles:
            if len(cycle) > 1:
                for i in range(len(cycle)):
                    mapping[cycle[i]] = cycle[(i + 1) % len(cycle)]
        return cls(n, mapping)
    
    def __call__(self, i: int) -> int:
        """Apply the permutation to element i"""
        return self.mapping.get(i, i)
    
    def __mul__(self, other: 'Permutation') -> 'Permutation':
        """Compose permutations (self ∘ other): apply other first, then self"""
        if self.n != other.n:
            raise ValueError("Permutations must have same degree")
        new_mapping = {i: self(other(i)) for i in range(1, self.n + 1)}
        return Permutation(self.n, new_mapping)
    
    def inverse(self) -> 'Permutation':
        """Compute the inverse permutation"""
        new_mapping = {v: k for k, v in self.mapping.items()}
        return Permutation(self.n, new_mapping)
    
    def __pow__(self, exp: int) -> 'Permutation':
        """Compute power of permutation"""
        if exp == 0:
            return Permutation(self.n)  # Identity
        elif exp < 0:
            return self.inverse() ** (-exp)
        else:
            result = Permutation(self.n)  # Identity
            for _ in range(exp):
                result = result * self
            return result
    
    def to_cycles(self) -> List[Tuple[int, ...]]:
        """Convert to cycle notation"""
        visited = set()
        cycles = []
        
        for start in range(1, self.n + 1):
            if start in visited:
                continue
            
            cycle = []
            current = start
            while current not in visited:
                visited.add(current)
                cycle.append(current)
                current = self(current)
            
            if len(cycle) > 1:  # Only include non-trivial cycles
                cycles.append(tuple(cycle))
        
        return cycles
    
    def order(self) -> int:
        """Compute the order of the permutation"""
        cycles = self.to_cycles()
        if not cycles:
            return 1
        # LCM of cycle lengths
        from math import gcd
        lcm = 1
        for cycle in cycles:
            lcm = lcm * len(cycle) // gcd(lcm, len(cycle))
        return lcm
    
    def sign(self) -> int:
        """Compute the sign of the permutation (+1 for even, -1 for odd)"""
        cycles = self.to_cycles()
        # Sign is (-1)^(n - number of cycles)
        num_cycles = len(cycles) + sum(1 for i in range(1, self.n + 1) 
                                       if self(i) == i)
        return (-1) ** (self.n - num_cycles)
    
    def is_even(self) -> bool:
        """Check if permutation is even"""
        return self.sign() == 1
    
    def __str__(self) -> str:
        cycles = self.to_cycles()
        if not cycles:
            return "e"
        return "".join(f"({' '.join(map(str, cycle))})" for cycle in cycles)
    
    def __format__(self, format_spec):
        """Support for formatted string output."""
        return format(str(self), format_spec)
    
    def __eq__(self, other: 'Permutation') -> bool:
        return self.n == other.n and self.mapping == other.mapping
    
    def __hash__(self) -> int:
        return hash((self.n, tuple(sorted(self.mapping.items()))))


def generate_3cycles(n: int) -> List[Permutation]:
    """Generate all 3-cycles in S_n"""
    three_cycles = []
    for triple in combinations(range(1, n + 1), 3):
        # Each triple gives 2 three-cycles: (abc) and (acb)
        three_cycles.append(Permutation.from_cycle(n, triple))
        three_cycles.append(Permutation.from_cycle(n, (triple[0], triple[2], triple[1])))
    return three_cycles


def count_3cycles(n: int) -> int:
    """Count the number of 3-cycles in S_n"""
    return n * (n - 1) * (n - 2) // 3


def commutator(sigma: Permutation, tau: Permutation) -> Permutation:
    """Compute the commutator [sigma, tau] = sigma * tau * sigma^-1 * tau^-1"""
    return sigma * tau * sigma.inverse() * tau.inverse()


def is_3cycle(perm: Permutation) -> bool:
    """Check if a permutation is a 3-cycle"""
    cycles = perm.to_cycles()
    return len(cycles) == 1 and len(cycles[0]) == 3


# ============================================================================
# Examples from concrete_examples.md
# ============================================================================

def example1_s3_structure():
    """Example 1: Computing with 3-cycles in S_3"""
    print("=" * 70)
    print("EXAMPLE 1: S_3 Structure and 3-Cycles")
    print("=" * 70)
    
    # The two 3-cycles in S_3
    alpha = Permutation.from_cycle(3, (1, 2, 3))
    beta = Permutation.from_cycle(3, (1, 3, 2))
    
    print(f"\nα = {alpha}")
    print(f"β = {beta}")
    print(f"\nβ = α^-1? {beta == alpha.inverse()}")
    print(f"β = α^2? {beta == alpha ** 2}")
    
    # Show that A_3 = <alpha> is cyclic
    print(f"\nA_3 = <α> = {{e, α, α²}}")
    print(f"  e  = {Permutation(3)}")
    print(f"  α  = {alpha}")
    print(f"  α² = {alpha ** 2}")
    
    # Verify order
    print(f"\nOrder of α: {alpha.order()}")
    print(f"α³ = {alpha ** 3} (identity)")


def example2_noncommuting_3cycles():
    """Example 2: Non-commuting 3-cycles in A_5"""
    print("\n" + "=" * 70)
    print("EXAMPLE 2: Non-Commuting 3-Cycles in A_5")
    print("=" * 70)
    
    sigma = Permutation.from_cycle(5, (1, 2, 3))
    tau = Permutation.from_cycle(5, (3, 4, 5))
    
    print(f"\nσ = {sigma}")
    print(f"τ = {tau}")
    
    # Compose both ways
    sigma_tau = sigma * tau
    tau_sigma = tau * sigma
    
    print(f"\nσ ∘ τ = {sigma_tau}")
    print(f"τ ∘ σ = {tau_sigma}")
    
    print(f"\nDo they commute? {sigma_tau == tau_sigma}")
    print(f"σ ∘ τ is a {len(sigma_tau.to_cycles()[0])}-cycle")
    print(f"τ ∘ σ is a {len(tau_sigma.to_cycles()[0])}-cycle")
    
    # Both are 5-cycles but different!
    print(f"\nBoth are even permutations in A_5:")
    print(f"  σ ∘ τ is even: {sigma_tau.is_even()}")
    print(f"  τ ∘ σ is even: {tau_sigma.is_even()}")


def example3_cubic_galois_group():
    """Example 3: Structure of Galois group for x³ - 2"""
    print("\n" + "=" * 70)
    print("EXAMPLE 3: Galois Group of x³ - 2")
    print("=" * 70)
    
    print("\nPolynomial: f(x) = x³ - 2")
    print("Splitting field: ℚ(∛2, ω) where ω = e^(2πi/3)")
    print("\nGalois group: S_3 (order 6)")
    
    # Generate S_3
    s3_elements = []
    for perm_tuple in permutations([1, 2, 3]):
        mapping = {i+1: perm_tuple[i] for i in range(3)}
        s3_elements.append(Permutation(3, mapping))
    
    print(f"\nAll elements of S_3:")
    for i, perm in enumerate(s3_elements, 1):
        cycles = perm.to_cycles()
        parity = "even" if perm.is_even() else "odd"
        print(f"  {i}. {perm:20s} ({parity})")
    
    # The alternating subgroup A_3
    a3_elements = [p for p in s3_elements if p.is_even()]
    print(f"\nA_3 (even permutations): {len(a3_elements)} elements")
    for perm in a3_elements:
        print(f"  {perm}")
    
    print(f"\nA_3 consists of: identity and two 3-cycles")
    print(f"A_3 ≅ ℤ_3 (cyclic group)")
    print(f"This corresponds to the field ℚ(ω) fixed by the 3-cycle")


def example4_a5_statistics():
    """Statistics about 3-cycles in A_5"""
    print("\n" + "=" * 70)
    print("EXAMPLE 4: 3-Cycles in A_5")
    print("=" * 70)
    
    num_3cycles = count_3cycles(5)
    print(f"\nNumber of 3-cycles in S_5/A_5: {num_3cycles}")
    
    # List all 3-cycles
    three_cycles = generate_3cycles(5)
    print(f"\nAll {len(three_cycles)} three-cycles:")
    for i, cycle in enumerate(three_cycles, 1):
        print(f"  {i:2d}. {cycle}")
    
    # Verify they're all even
    all_even = all(c.is_even() for c in three_cycles)
    print(f"\nAll 3-cycles are even (in A_5): {all_even}")
    
    print(f"\nThese 20 three-cycles generate all of A_5 (order 60)")


def example5_commutator_of_3cycles():
    """Example 7 from concrete_examples.md: Commutator computation"""
    print("\n" + "=" * 70)
    print("EXAMPLE 5: Commutator of 3-Cycles in A_5")
    print("=" * 70)
    
    sigma = Permutation.from_cycle(5, (1, 2, 3))
    tau = Permutation.from_cycle(5, (3, 4, 5))
    
    print(f"\nσ = {sigma}")
    print(f"τ = {tau}")
    
    # Compute commutator
    comm = commutator(sigma, tau)
    
    print(f"\n[σ, τ] = σ ∘ τ ∘ σ⁻¹ ∘ τ⁻¹")
    print(f"      = {comm}")
    
    cycles = comm.to_cycles()
    if cycles:
        print(f"\nThe commutator is a {len(cycles[0])}-cycle!")
    
    print(f"Is it even? {comm.is_even()}")
    print(f"Order: {comm.order()}")
    
    print("\nThis shows that commutators of 3-cycles can generate")
    print("other permutations in A_5, contributing to its non-solvability.")


def example6_a4_structure():
    """Structure of A_4 showing the Klein four-group"""
    print("\n" + "=" * 70)
    print("EXAMPLE 6: A_4 Structure and Klein Four-Group")
    print("=" * 70)
    
    # Generate all even permutations of 4 elements
    a4_elements = []
    for perm_tuple in permutations([1, 2, 3, 4]):
        mapping = {i+1: perm_tuple[i] for i in range(4)}
        perm = Permutation(4, mapping)
        if perm.is_even():
            a4_elements.append(perm)
    
    print(f"\n|A_4| = {len(a4_elements)}")
    
    # Find 3-cycles
    three_cycles_a4 = [p for p in a4_elements if is_3cycle(p)]
    print(f"Number of 3-cycles in A_4: {len(three_cycles_a4)}")
    
    # Find double transpositions (Klein four-group elements)
    v4_elements = [Permutation(4)]  # Identity
    for p in a4_elements:
        cycles = p.to_cycles()
        if len(cycles) == 2 and all(len(c) == 2 for c in cycles):
            v4_elements.append(p)
    
    print(f"\nKlein four-group V_4 in A_4:")
    for perm in v4_elements:
        print(f"  {perm}")
    
    print(f"\n|V_4| = {len(v4_elements)}")
    print(f"|A_4 / V_4| = {len(a4_elements) // len(v4_elements)} ≅ ℤ_3")
    print(f"\nThis quotient ℤ_3 corresponds to the 3-cycle structure")
    print(f"that makes A_4 solvable (unlike A_5)!")


def analyze_polynomial_solvability():
    """Summary table of solvability by degree"""
    print("\n" + "=" * 70)
    print("POLYNOMIAL SOLVABILITY SUMMARY")
    print("=" * 70)
    
    data = [
        (1, "Trivial", 1, "No", "Yes", "Yes"),
        (2, "S_2 or ℤ_2", 2, "No", "Yes", "Yes"),
        (3, "S_3 or A_3", 6, "Yes (A_3 ≅ ℤ_3)", "Yes", "Yes"),
        (4, "S_4 or A_4", 24, "Yes (8 in A_4)", "Yes", "Yes"),
        (5, "S_5 or A_5", 120, "Yes (20 in A_5)", "NO", "NO"),
        (6, "S_6 or A_6", 720, "Yes (40 in A_6)", "NO", "NO"),
    ]
    
    print(f"\n{'Deg':>3} | {'Galois Group':15} | {'Order':>5} | {'3-cycles?':15} | {'Solv?':5} | {'Radical?':7}")
    print("-" * 80)
    
    for row in data:
        deg, gal, order, three_cyc, solv, rad = row
        print(f"{deg:3d} | {gal:15s} | {order:5d} | {three_cyc:15s} | {solv:5s} | {rad:7s}")
    
    print("\nKey insight: The presence of 3-cycles alone doesn't determine")
    print("solvability. What matters is whether the 3-cycles generate")
    print("a SIMPLE NON-ABELIAN group (like A_5).")


# ============================================================================
# Main execution
# ============================================================================

if __name__ == "__main__":
    print("\n")
    print("*" * 70)
    print("*" + " " * 68 + "*")
    print("*" + "  3-CYCLES IN GALOIS THEORY: COMPUTATIONAL EXAMPLES".center(68) + "*")
    print("*" + " " * 68 + "*")
    print("*" * 70)
    
    example1_s3_structure()
    example2_noncommuting_3cycles()
    example3_cubic_galois_group()
    example4_a5_statistics()
    example5_commutator_of_3cycles()
    example6_a4_structure()
    analyze_polynomial_solvability()
    
    print("\n" + "=" * 70)
    print("CONCLUSION")
    print("=" * 70)
    print("""
The 3-cycle is the "atom of non-solvability":

• In A_3: 3-cycles form a CYCLIC (abelian) group → solvable
• In A_4: 3-cycles exist, but V_4 normal subgroup → solvable  
• In A_5: 3-cycles generate SIMPLE non-abelian group → NOT solvable

The non-commutativity of 3-cycles in A_5, combined with the lack
of normal subgroups, creates an irreducible algebraic structure that
blocks solvability by radicals.

This is why the general quintic cannot be solved!
    """)
    print("=" * 70)
    print()
