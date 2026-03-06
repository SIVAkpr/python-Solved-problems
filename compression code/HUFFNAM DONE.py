# Example Huffman coding implementation
# Distributions are represented as dictionaries of { 'symbol': probability }
# Codes are dictionaries too: { 'symbol': 'codeword' }

def huffman(p):
    
    assert(sum(p.values()) == 1.0) # Ensure probabilities sum to 1

    # Base case of only two symbols, assign 0 or 1 arbitrarily
    if(len(p) == 2):
        return dict(zip(p.keys(), ['0', '1']))

    # Create a new distribution by merging lowest prob. pair
    p_prime = p.copy()
    a1, a2 = lowest_prob_pair(p)
    p1, p2 = p_prime.pop(a1), p_prime.pop(a2)

    p_prime[a1 + a2] = p1 + p2

    # Recurse and construct code on new distribution
    c = huffman(p_prime)
    ca1a2 = c.pop(a1 + a2)
    c[a1], c[a2] = ca1a2 + '0', ca1a2 + '1'

    return c

def lowest_prob_pair(p):
    
    assert(len(p) >= 2)  # Ensure there are at least 2 symbols in the dist.

    sorted_p = sorted(p.items(), key=lambda item: item[1])
    return sorted_p[0][0], sorted_p[1][0]


#LENGTH
def avg_code_length(code, p):
    
    return sum(p[symbol] * len(codeword) for symbol, codeword in code.items())

#ENTROPY
import math

def entropy(p):
   
    return -sum(prob * math.log2(prob) for prob in p.values())
#EFFICIENCY
def efficiency(p, code):
    
    h = entropy(p)
    l = avg_code_length(code, p)
    return (h / l) * 100 if l > 0 else 0
#VARIANCE
def variance_code_length(code, p):
   
    avg_len = avg_code_length(code, p)
    return sum(p[symbol] * (len(code[symbol]) - avg_len) ** 2 for symbol in p)

#REDUNDANCY
def redundancy(p, code):
    
    return avg_code_length(code, p) - entropy(p)


# Example execution
ex1 = { 'a': 0.25, 'b': 0.25, 'c': 0.2, 'd': 0.15, 'e': 0.15 }

code1 = huffman(ex1)
#PRINT LENGTH
print("Code 1:", code1)
print("Average code length for ex1:", avg_code_length(code1, ex1))
#PRINT ENTROPY
print(f"Entropy of ex1: {entropy(ex1):.4f}")
print(f"Efficiency of ex1: {efficiency(ex1, code1):.2f}%")
print(f"Variance of code length for ex1: {variance_code_length(code1, ex1):.2f}")
print(f"Redundancy of ex1: {redundancy(ex1, code1):.2f}")
