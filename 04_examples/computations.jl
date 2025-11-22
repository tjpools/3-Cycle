# Permutation Computations in Julia
# Demonstrates Julia's performance and type system for group theory

using LinearAlgebra
using Printf

"""
    Permutation

A permutation represented in one-line notation.
Uses parametric type for flexibility and zero-cost abstractions.
"""
struct Permutation{T<:Integer}
    mapping::Vector{T}
    
    function Permutation(mapping::Vector{T}) where T<:Integer
        n = length(mapping)
        if sort(mapping) != collect(1:n)
            error("Invalid permutation: must be a bijection of 1:$n")
        end
        new{T}(mapping)
    end
end

# Convenience constructor from tuple notation
Permutation(args::Integer...) = Permutation(collect(args))

"""
    identity_permutation(n)

Create the identity permutation of size n.
"""
identity_permutation(n::Integer) = Permutation(collect(1:n))

"""
Base.show for pretty printing
"""
function Base.show(io::IO, p::Permutation)
    print(io, "Permutation(", join(p.mapping, ", "), ")")
end

"""
    degree(p::Permutation)

Return the degree (size) of the permutation.
"""
degree(p::Permutation) = length(p.mapping)

"""
    compose(p1::Permutation, p2::Permutation)

Compose two permutations: (p1 ∘ p2)(i) = p1(p2(i))
Julia's multiple dispatch makes this elegant.
"""
function compose(p1::Permutation, p2::Permutation)
    if degree(p1) != degree(p2)
        error("Cannot compose permutations of different degrees")
    end
    Permutation([p1.mapping[p2.mapping[i]] for i in 1:degree(p1)])
end

# Operator overloading for natural notation
Base.:*(p1::Permutation, p2::Permutation) = compose(p1, p2)

"""
    inverse(p::Permutation)

Compute the inverse permutation.
"""
function Base.inv(p::Permutation)
    n = degree(p)
    inv_mapping = zeros(Int, n)
    for i in 1:n
        inv_mapping[p.mapping[i]] = i
    end
    Permutation(inv_mapping)
end

"""
    apply(p::Permutation, i::Integer)

Apply permutation to element i.
"""
apply(p::Permutation, i::Integer) = p.mapping[i]

# Function call syntax: p(i)
(p::Permutation)(i::Integer) = apply(p, i)

"""
    order(p::Permutation)

Compute the order of a permutation (smallest k where p^k = identity).
"""
function order(p::Permutation)
    n = degree(p)
    current = p
    k = 1
    id = identity_permutation(n)
    
    while current.mapping != id.mapping
        current = current * p
        k += 1
        if k > factorial(n)  # Safety check
            error("Order computation exceeded factorial($n)")
        end
    end
    
    return k
end

"""
    to_cycles(p::Permutation)

Convert permutation to cycle notation.
Returns vector of cycles (each cycle is a vector).
"""
function to_cycles(p::Permutation)
    n = degree(p)
    visited = falses(n)
    cycles = Vector{Vector{Int}}()
    
    for start in 1:n
        if visited[start]
            continue
        end
        
        cycle = Int[]
        current = start
        
        while !visited[current]
            visited[current] = true
            push!(cycle, current)
            current = p.mapping[current]
        end
        
        # Only include non-trivial cycles
        if length(cycle) > 1
            push!(cycles, cycle)
        end
    end
    
    return cycles
end

"""
    from_cycles(cycles::Vector{Vector{Int}}, n::Integer)

Create permutation from cycle notation.
"""
function from_cycles(cycles::Vector{Vector{Int}}, n::Integer)
    mapping = collect(1:n)
    
    for cycle in cycles
        if length(cycle) < 2
            continue
        end
        for i in 1:length(cycle)-1
            mapping[cycle[i]] = cycle[i+1]
        end
        mapping[cycle[end]] = cycle[1]
    end
    
    return Permutation(mapping)
end

# Convenience: single cycle
from_cycle(cycle::Vector{Int}, n::Integer) = from_cycles([cycle], n)

"""
    cycle_type(p::Permutation)

Return the cycle type as a sorted vector of cycle lengths.
"""
function cycle_type(p::Permutation)
    cycles = to_cycles(p)
    lengths = [length(c) for c in cycles]
    # Add 1-cycles (fixed points)
    num_fixed = degree(p) - sum(lengths)
    append!(lengths, ones(Int, num_fixed))
    return sort(lengths, rev=true)
end

"""
    sign(p::Permutation)

Compute the sign (parity) of a permutation.
Returns 1 for even, -1 for odd.
"""
function Base.sign(p::Permutation)
    cycles = to_cycles(p)
    # Each cycle of length k contributes (k-1) transpositions
    num_transpositions = sum(length(c) - 1 for c in cycles)
    return iseven(num_transpositions) ? 1 : -1
end

"""
    is_even(p::Permutation)

Check if permutation is even.
"""
is_even(p::Permutation) = sign(p) == 1

"""
    commutator(p1::Permutation, p2::Permutation)

Compute the commutator [p1, p2] = p1 * p2 * inv(p1) * inv(p2)
"""
function commutator(p1::Permutation, p2::Permutation)
    return p1 * p2 * inv(p1) * inv(p2)
end

"""
    conjugate(p::Permutation, g::Permutation)

Compute the conjugate g * p * inv(g)
"""
function conjugate(p::Permutation, g::Permutation)
    return g * p * inv(g)
end

"""
    power(p::Permutation, k::Integer)

Compute p^k efficiently using binary exponentiation.
"""
function Base.:^(p::Permutation, k::Integer)
    if k < 0
        return inv(p)^(-k)
    elseif k == 0
        return identity_permutation(degree(p))
    elseif k == 1
        return p
    end
    
    # Binary exponentiation
    result = identity_permutation(degree(p))
    base = p
    
    while k > 0
        if isodd(k)
            result = result * base
        end
        base = base * base
        k = k >> 1
    end
    
    return result
end

"""
    generate_group(generators::Vector{Permutation})

Generate a group from a set of generators using orbit algorithm.
Returns all elements of the generated group.
"""
function generate_group(generators::Vector{<:Permutation})
    if isempty(generators)
        return Permutation[]
    end
    
    n = degree(generators[1])
    elements = Set{Vector{Int}}()
    queue = copy(generators)
    
    # Add identity
    id = identity_permutation(n)
    push!(elements, id.mapping)
    
    # Add generators
    for g in generators
        push!(elements, g.mapping)
    end
    
    # BFS to generate all elements
    while !isempty(queue)
        current = popfirst!(queue)
        
        for gen in generators
            # Multiply on both sides
            for p in [current * gen, gen * current]
                if !(p.mapping in elements)
                    push!(elements, p.mapping)
                    push!(queue, p)
                end
            end
        end
    end
    
    return [Permutation(m) for m in elements]
end

"""
    format_cycles(p::Permutation)

Format permutation in standard cycle notation as a string.
"""
function format_cycles(p::Permutation)
    cycles = to_cycles(p)
    
    if isempty(cycles)
        return "e"  # Identity
    end
    
    cycle_strs = ["(" * join(c, " ") * ")" for c in cycles]
    return join(cycle_strs, "")
end

# ============================================================================
# EXAMPLES: Demonstrating Julia's performance and elegance
# ============================================================================

"""
Example 1: Basic 3-cycle properties
"""
function example1_three_cycle_basics()
    println("\n" * "="^70)
    println("EXAMPLE 1: Three-Cycle Properties")
    println("="^70)
    
    # Create the 3-cycle (1 2 3)
    σ = from_cycle([1, 2, 3], 5)
    println("\nσ = (1 2 3) = ", σ)
    println("Cycle notation: ", format_cycles(σ))
    println("Order: ", order(σ))
    println("Sign: ", sign(σ) == 1 ? "even (+1)" : "odd (-1)")
    
    # Powers
    println("\nPowers of σ:")
    for k in 1:4
        σk = σ^k
        println("  σ^$k = ", format_cycles(σk))
    end
    
    # Inverse
    σ_inv = inv(σ)
    println("\nInverse:")
    println("  σ^(-1) = ", format_cycles(σ_inv))
    println("  σ * σ^(-1) = ", format_cycles(σ * σ_inv))
end

"""
Example 2: Non-commutativity in A5
"""
function example2_noncommutativity()
    println("\n" * "="^70)
    println("EXAMPLE 2: Non-commutativity of 3-cycles in A5")
    println("="^70)
    
    σ = from_cycle([1, 2, 3], 5)
    τ = from_cycle([3, 4, 5], 5)
    
    println("\nσ = ", format_cycles(σ))
    println("τ = ", format_cycles(τ))
    
    στ = σ * τ
    τσ = τ * σ
    
    println("\nProducts:")
    println("  σ * τ = ", format_cycles(στ))
    println("  τ * σ = ", format_cycles(τσ))
    println("\n  Equal? ", στ.mapping == τσ.mapping)
    
    # Commutator
    comm = commutator(σ, τ)
    println("\nCommutator [σ,τ] = σ*τ*σ^(-1)*τ^(-1):")
    println("  ", format_cycles(comm))
    println("  Is identity? ", comm.mapping == identity_permutation(5).mapping)
end

"""
Example 3: Generating A3
"""
function example3_generate_a3()
    println("\n" * "="^70)
    println("EXAMPLE 3: Generating A3 with a single 3-cycle")
    println("="^70)
    
    σ = from_cycle([1, 2, 3], 3)
    println("\nGenerator: σ = ", format_cycles(σ))
    
    group = generate_group([σ])
    println("\nGenerated group has ", length(group), " elements:")
    
    for (i, p) in enumerate(sort(group, by=p->p.mapping))
        println("  $i. ", format_cycles(p), " → ", p.mapping)
    end
    
    println("\nVerification: A3 ≅ Z3 (cyclic group of order 3)")
end

"""
Example 4: 3-cycles in A4
"""
function example4_a4_three_cycles()
    println("\n" * "="^70)
    println("EXAMPLE 4: All 3-cycles in A4")
    println("="^70)
    
    # All 3-cycles in S4 (8 total)
    all_3cycles = [
        from_cycle([1, 2, 3], 4),
        from_cycle([1, 2, 4], 4),
        from_cycle([1, 3, 2], 4),
        from_cycle([1, 3, 4], 4),
        from_cycle([1, 4, 2], 4),
        from_cycle([1, 4, 3], 4),
        from_cycle([2, 3, 4], 4),
        from_cycle([2, 4, 3], 4),
    ]
    
    println("\nAll 3-cycles in A4:")
    for (i, σ) in enumerate(all_3cycles)
        println("  $i. ", format_cycles(σ), " sign: ", sign(σ))
    end
    
    # Generate A4 from two 3-cycles
    σ = from_cycle([1, 2, 3], 4)
    τ = from_cycle([1, 2, 4], 4)
    
    println("\nGenerating A4 from σ = ", format_cycles(σ), " and τ = ", format_cycles(τ))
    a4 = generate_group([σ, τ])
    println("Generated group size: ", length(a4))
    if length(a4) == 12
        println("Expected |A4| = 12 ✓")
    end
end

"""
Example 5: 3-cycles generate A5
"""
function example5_a5_generation()
    println("\n" * "="^70)
    println("EXAMPLE 5: 3-cycles generate A5")
    println("="^70)
    
    σ = from_cycle([1, 2, 3], 5)
    τ = from_cycle([3, 4, 5], 5)
    
    println("\nGenerators:")
    println("  σ = ", format_cycles(σ))
    println("  τ = ", format_cycles(τ))
    
    println("\nGenerating A5... (this may take a moment)")
    @time a5 = generate_group([σ, τ])
    
    println("\nGenerated group size: ", length(a5))
    if length(a5) == 60
        println("Expected |A5| = 60 ✓")
    end
    
    # Count 3-cycles
    three_cycles = filter(p -> cycle_type(p) == [3, 1, 1], a5)
    println("\nNumber of 3-cycles in A5: ", length(three_cycles))
    if length(three_cycles) == 20
        println("Expected: 20 ✓")
    end
end

"""
Example 6: Conjugacy class of 3-cycles in A5
"""
function example6_conjugacy_class()
    println("\n" * "="^70)
    println("EXAMPLE 6: Conjugacy class of 3-cycles in A5")
    println("="^70)
    
    σ = from_cycle([1, 2, 3], 5)
    τ = from_cycle([3, 4, 5], 5)
    
    # Generate A5
    println("\nGenerating A5...")
    @time a5 = generate_group([σ, τ])
    
    # Find conjugacy class of (1 2 3)
    base_3cycle = from_cycle([1, 2, 3], 5)
    conjugacy_class = Set{Vector{Int}}()
    
    println("\nComputing conjugacy class of ", format_cycles(base_3cycle), "...")
    for g in a5
        conjugate_elem = conjugate(base_3cycle, g)
        push!(conjugacy_class, conjugate_elem.mapping)
    end
    
    println("\nConjugacy class size: ", length(conjugacy_class))
    if length(conjugacy_class) == 20
        println("Expected: 20 (all 3-cycles form one conjugacy class in A5) ✓")
    end
end

"""
Example 7: Performance comparison - computing large groups
"""
function example7_performance()
    println("\n" * "="^70)
    println("EXAMPLE 7: Performance Test")
    println("="^70)
    
    println("\nGenerating A5 (60 elements):")
    σ = from_cycle([1, 2, 3], 5)
    τ = from_cycle([3, 4, 5], 5)
    @time a5 = generate_group([σ, τ])
    println("  Size: ", length(a5))
    
    println("\nComputing 1000 random compositions:")
    n = 1000
    perms = rand(a5, n)
    @time begin
        for i in 1:n-1
            _ = perms[i] * perms[i+1]
        end
    end
    
    println("\nComputing orders of all elements in A5:")
    @time begin
        orders = [order(p) for p in a5]
    end
    println("  Order distribution: ", sort(unique(orders)))
end

# ============================================================================
# MAIN: Run all examples
# ============================================================================

function main()
    println("\n")
    println("╔════════════════════════════════════════════════════════════════════╗")
    println("║                                                                    ║")
    println("║          PERMUTATION COMPUTATIONS IN JULIA                         ║")
    println("║          Demonstrating 3-cycles in Galois Theory                   ║")
    println("║                                                                    ║")
    println("╚════════════════════════════════════════════════════════════════════╝")
    
    example1_three_cycle_basics()
    example2_noncommutativity()
    example3_generate_a3()
    example4_a4_three_cycles()
    example5_a5_generation()
    example6_conjugacy_class()
    example7_performance()
    
    println("\n" * "="^70)
    println("All examples completed!")
    println("="^70 * "\n")
end

# Run if executed directly
if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
