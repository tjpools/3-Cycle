// Permutation Computations in Rust
// Demonstrates Rust's type safety and performance for group theory

use std::collections::{HashSet, VecDeque};
use std::fmt;

/// A permutation represented in one-line notation.
/// The type system ensures validity at compile time where possible.
#[derive(Debug, Clone, PartialEq, Eq, Hash)]
pub struct Permutation {
    mapping: Vec<usize>,
}

impl Permutation {
    /// Create a new permutation from a mapping vector.
    /// Returns Error if the mapping is not a valid permutation.
    pub fn new(mapping: Vec<usize>) -> Result<Self, String> {
        let n = mapping.len();
        let mut sorted = mapping.clone();
        sorted.sort();
        
        if sorted != (1..=n).collect::<Vec<_>>() {
            return Err(format!(
                "Invalid permutation: must be a bijection of 1..={}",
                n
            ));
        }
        
        Ok(Permutation { mapping })
    }
    
    /// Create a permutation without validation (unsafe but fast).
    /// SAFETY: Caller must ensure mapping is a valid permutation.
    pub unsafe fn new_unchecked(mapping: Vec<usize>) -> Self {
        Permutation { mapping }
    }
    
    /// Create the identity permutation of size n.
    pub fn identity(n: usize) -> Self {
        Permutation {
            mapping: (1..=n).collect(),
        }
    }
    
    /// Get the degree (size) of this permutation.
    pub fn degree(&self) -> usize {
        self.mapping.len()
    }
    
    /// Apply this permutation to element i (1-indexed).
    pub fn apply(&self, i: usize) -> usize {
        self.mapping[i - 1]
    }
    
    /// Compose two permutations: (self ∘ other)(i) = self(other(i))
    pub fn compose(&self, other: &Permutation) -> Result<Self, String> {
        if self.degree() != other.degree() {
            return Err("Cannot compose permutations of different degrees".to_string());
        }
        
        let mapping = (1..=self.degree())
            .map(|i| self.apply(other.apply(i)))
            .collect();
        
        // SAFETY: Composition of valid permutations is valid
        Ok(unsafe { Permutation::new_unchecked(mapping) })
    }
    
    /// Compute the inverse permutation.
    pub fn inverse(&self) -> Self {
        let n = self.degree();
        let mut inv_mapping = vec![0; n];
        
        for i in 1..=n {
            inv_mapping[self.mapping[i - 1] - 1] = i;
        }
        
        // SAFETY: Inverse of valid permutation is valid
        unsafe { Permutation::new_unchecked(inv_mapping) }
    }
    
    /// Compute the order of this permutation.
    pub fn order(&self) -> usize {
        let n = self.degree();
        let mut current = self.clone();
        let id = Self::identity(n);
        let mut k = 1;
        
        while current != id {
            current = current.compose(self).unwrap();
            k += 1;
            
            if k > 10000 {
                panic!("Order computation exceeded safety limit");
            }
        }
        
        k
    }
    
    /// Convert to cycle notation.
    pub fn to_cycles(&self) -> Vec<Vec<usize>> {
        let n = self.degree();
        let mut visited = vec![false; n];
        let mut cycles = Vec::new();
        
        for start in 1..=n {
            if visited[start - 1] {
                continue;
            }
            
            let mut cycle = Vec::new();
            let mut current = start;
            
            while !visited[current - 1] {
                visited[current - 1] = true;
                cycle.push(current);
                current = self.apply(current);
            }
            
            // Only include non-trivial cycles
            if cycle.len() > 1 {
                cycles.push(cycle);
            }
        }
        
        cycles
    }
    
    /// Create a permutation from cycle notation.
    pub fn from_cycles(cycles: &[Vec<usize>], n: usize) -> Result<Self, String> {
        let mut mapping: Vec<usize> = (1..=n).collect();
        
        for cycle in cycles {
            if cycle.len() < 2 {
                continue;
            }
            
            for i in 0..cycle.len() - 1 {
                mapping[cycle[i] - 1] = cycle[i + 1];
            }
            mapping[cycle[cycle.len() - 1] - 1] = cycle[0];
        }
        
        Self::new(mapping)
    }
    
    /// Create from a single cycle.
    pub fn from_cycle(cycle: &[usize], n: usize) -> Result<Self, String> {
        Self::from_cycles(&[cycle.to_vec()], n)
    }
    
    /// Get the cycle type as a sorted vector of cycle lengths.
    pub fn cycle_type(&self) -> Vec<usize> {
        let cycles = self.to_cycles();
        let mut lengths: Vec<usize> = cycles.iter().map(|c| c.len()).collect();
        
        // Add 1-cycles (fixed points)
        let num_fixed = self.degree() - lengths.iter().sum::<usize>();
        lengths.extend(vec![1; num_fixed]);
        
        lengths.sort_by(|a, b| b.cmp(a)); // Descending order
        lengths
    }
    
    /// Compute the sign (parity) of this permutation.
    /// Returns 1 for even, -1 for odd.
    pub fn sign(&self) -> i32 {
        let cycles = self.to_cycles();
        let num_transpositions: usize = cycles.iter().map(|c| c.len() - 1).sum();
        
        if num_transpositions % 2 == 0 {
            1
        } else {
            -1
        }
    }
    
    /// Check if this permutation is even.
    pub fn is_even(&self) -> bool {
        self.sign() == 1
    }
    
    /// Compute the commutator [self, other] = self * other * self^-1 * other^-1
    pub fn commutator(&self, other: &Permutation) -> Result<Self, String> {
        let self_inv = self.inverse();
        let other_inv = other.inverse();
        
        self.compose(other)?
            .compose(&self_inv)?
            .compose(&other_inv)
    }
    
    /// Compute the conjugate g * self * g^-1
    pub fn conjugate(&self, g: &Permutation) -> Result<Self, String> {
        let g_inv = g.inverse();
        g.compose(self)?.compose(&g_inv)
    }
    
    /// Raise this permutation to the k-th power.
    pub fn pow(&self, k: i32) -> Self {
        if k < 0 {
            return self.inverse().pow(-k);
        } else if k == 0 {
            return Self::identity(self.degree());
        } else if k == 1 {
            return self.clone();
        }
        
        // Binary exponentiation
        let mut result = Self::identity(self.degree());
        let mut base = self.clone();
        let mut exp = k as usize;
        
        while exp > 0 {
            if exp % 2 == 1 {
                result = result.compose(&base).unwrap();
            }
            base = base.compose(&base).unwrap();
            exp /= 2;
        }
        
        result
    }
    
    /// Format in cycle notation as a string.
    pub fn format_cycles(&self) -> String {
        let cycles = self.to_cycles();
        
        if cycles.is_empty() {
            return "e".to_string();
        }
        
        cycles
            .iter()
            .map(|c| format!("({})", c.iter().map(|x| x.to_string()).collect::<Vec<_>>().join(" ")))
            .collect::<Vec<_>>()
            .join("")
    }
}

impl fmt::Display for Permutation {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        write!(f, "Permutation({})", 
               self.mapping.iter().map(|x| x.to_string()).collect::<Vec<_>>().join(", "))
    }
}

/// Generate a group from a set of generators.
pub fn generate_group(generators: &[Permutation]) -> Vec<Permutation> {
    if generators.is_empty() {
        return vec![];
    }
    
    let n = generators[0].degree();
    let mut elements: HashSet<Vec<usize>> = HashSet::new();
    let mut queue: VecDeque<Permutation> = VecDeque::new();
    
    // Add identity
    let id = Permutation::identity(n);
    elements.insert(id.mapping.clone());
    
    // Add generators
    for g in generators {
        elements.insert(g.mapping.clone());
        queue.push_back(g.clone());
    }
    
    // BFS to generate all elements
    while let Some(current) = queue.pop_front() {
        for gen in generators {
            // Multiply on both sides
            for p in vec![current.compose(gen).unwrap(), gen.compose(&current).unwrap()] {
                if !elements.contains(&p.mapping) {
                    elements.insert(p.mapping.clone());
                    queue.push_back(p);
                }
            }
        }
    }
    
    elements.into_iter().map(|m| unsafe { Permutation::new_unchecked(m) }).collect()
}

// ============================================================================
// EXAMPLES
// ============================================================================

fn example1_three_cycle_basics() {
    println!("\n{}", "=".repeat(70));
    println!("EXAMPLE 1: Three-Cycle Properties");
    println!("{}", "=".repeat(70));
    
    let sigma = Permutation::from_cycle(&[1, 2, 3], 5).unwrap();
    println!("\nσ = (1 2 3) = {}", sigma);
    println!("Cycle notation: {}", sigma.format_cycles());
    println!("Order: {}", sigma.order());
    println!("Sign: {}", if sigma.is_even() { "even (+1)" } else { "odd (-1)" });
    
    println!("\nPowers of σ:");
    for k in 1..=4 {
        let sigma_k = sigma.pow(k);
        println!("  σ^{} = {}", k, sigma_k.format_cycles());
    }
    
    let sigma_inv = sigma.inverse();
    println!("\nInverse:");
    println!("  σ^(-1) = {}", sigma_inv.format_cycles());
    println!("  σ * σ^(-1) = {}", sigma.compose(&sigma_inv).unwrap().format_cycles());
}

fn example2_noncommutativity() {
    println!("\n{}", "=".repeat(70));
    println!("EXAMPLE 2: Non-commutativity of 3-cycles in A5");
    println!("{}", "=".repeat(70));
    
    let sigma = Permutation::from_cycle(&[1, 2, 3], 5).unwrap();
    let tau = Permutation::from_cycle(&[3, 4, 5], 5).unwrap();
    
    println!("\nσ = {}", sigma.format_cycles());
    println!("τ = {}", tau.format_cycles());
    
    let sigma_tau = sigma.compose(&tau).unwrap();
    let tau_sigma = tau.compose(&sigma).unwrap();
    
    println!("\nProducts:");
    println!("  σ * τ = {}", sigma_tau.format_cycles());
    println!("  τ * σ = {}", tau_sigma.format_cycles());
    println!("\n  Equal? {}", sigma_tau == tau_sigma);
    
    let comm = sigma.commutator(&tau).unwrap();
    println!("\nCommutator [σ,τ] = σ*τ*σ^(-1)*τ^(-1):");
    println!("  {}", comm.format_cycles());
    println!("  Is identity? {}", comm == Permutation::identity(5));
}

fn example3_generate_a3() {
    println!("\n{}", "=".repeat(70));
    println!("EXAMPLE 3: Generating A3 with a single 3-cycle");
    println!("{}", "=".repeat(70));
    
    let sigma = Permutation::from_cycle(&[1, 2, 3], 3).unwrap();
    println!("\nGenerator: σ = {}", sigma.format_cycles());
    
    let group = generate_group(&[sigma]);
    println!("\nGenerated group has {} elements:", group.len());
    
    let mut sorted_group = group.clone();
    sorted_group.sort_by_key(|p| p.mapping.clone());
    
    for (i, p) in sorted_group.iter().enumerate() {
        println!("  {}. {} → {:?}", i + 1, p.format_cycles(), p.mapping);
    }
    
    println!("\nVerification: A3 ≅ Z3 (cyclic group of order 3)");
}

fn example4_a5_generation() {
    println!("\n{}", "=".repeat(70));
    println!("EXAMPLE 4: 3-cycles generate A5");
    println!("{}", "=".repeat(70));
    
    let sigma = Permutation::from_cycle(&[1, 2, 3], 5).unwrap();
    let tau = Permutation::from_cycle(&[3, 4, 5], 5).unwrap();
    
    println!("\nGenerators:");
    println!("  σ = {}", sigma.format_cycles());
    println!("  τ = {}", tau.format_cycles());
    
    println!("\nGenerating A5... (this may take a moment)");
    use std::time::Instant;
    let start = Instant::now();
    let a5 = generate_group(&[sigma, tau]);
    let duration = start.elapsed();
    
    println!("\nGenerated group size: {}", a5.len());
    println!("Time: {:?}", duration);
    if a5.len() == 60 {
        println!("Expected |A5| = 60 ✓");
    }
    
    // Count 3-cycles
    let three_cycles: Vec<_> = a5.iter()
        .filter(|p| p.cycle_type() == vec![3, 1, 1])
        .collect();
    println!("\nNumber of 3-cycles in A5: {}", three_cycles.len());
    if three_cycles.len() == 20 {
        println!("Expected: 20 ✓");
    }
}

fn example5_performance_test() {
    println!("\n{}", "=".repeat(70));
    println!("EXAMPLE 5: Performance Test");
    println!("{}", "=".repeat(70));
    
    use std::time::Instant;
    
    // Generate A5
    println!("\nGenerating A5 (60 elements):");
    let sigma = Permutation::from_cycle(&[1, 2, 3], 5).unwrap();
    let tau = Permutation::from_cycle(&[3, 4, 5], 5).unwrap();
    
    let start = Instant::now();
    let a5 = generate_group(&[sigma, tau]);
    let duration = start.elapsed();
    println!("  Time: {:?}", duration);
    println!("  Size: {}", a5.len());
    
    // Test compositions
    println!("\nComputing 10000 random compositions:");
    let n = 10000;
    let start = Instant::now();
    for i in 0..n-1 {
        let _ = a5[i % 60].compose(&a5[(i+1) % 60]);
    }
    let duration = start.elapsed();
    println!("  Time: {:?}", duration);
    println!("  Rate: {:.0} ops/sec", n as f64 / duration.as_secs_f64());
    
    // Test orders
    println!("\nComputing orders of all elements in A5:");
    let start = Instant::now();
    let orders: Vec<_> = a5.iter().map(|p| p.order()).collect();
    let duration = start.elapsed();
    println!("  Time: {:?}", duration);
    
    let mut unique_orders = orders.clone();
    unique_orders.sort();
    unique_orders.dedup();
    println!("  Order distribution: {:?}", unique_orders);
}

fn main() {
    println!("\n");
    println!("╔════════════════════════════════════════════════════════════════════╗");
    println!("║                                                                    ║");
    println!("║          PERMUTATION COMPUTATIONS IN RUST                          ║");
    println!("║          Demonstrating 3-cycles in Galois Theory                   ║");
    println!("║                                                                    ║");
    println!("╚════════════════════════════════════════════════════════════════════╝");
    
    example1_three_cycle_basics();
    example2_noncommutativity();
    example3_generate_a3();
    example4_a5_generation();
    example5_performance_test();
    
    println!("\n{}", "=".repeat(70));
    println!("All examples completed!");
    println!("{}\n", "=".repeat(70));
}
