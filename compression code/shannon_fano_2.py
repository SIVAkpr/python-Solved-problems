import math
def shannon_fano(p):
    '''Generate Shannon–Fano code for a given probability distribution.'''
    # Sort symbols by decreasing probability
    sorted_symbols = sorted(p.items(), key=lambda item: item[1], reverse=True)
    return _shannon_fano_recursive(sorted_symbols)

def _shannon_fano_recursive(symbols, prefix=''):
    if len(symbols) == 1:
        return {symbols[0][0]: prefix}

    # Find the split index that balances total probabilities
    total = sum(prob for _, prob in symbols)
    acc = 0
    split_index = 0
    for i, (_, prob) in enumerate(symbols):
        acc += prob
        if acc >= total / 2:
            split_index = i + 1
            break

    left = _shannon_fano_recursive(symbols[:split_index], prefix + '0')
    right = _shannon_fano_recursive(symbols[split_index:], prefix + '1')

    return {**left, **right}

# Metrics Calculation
def avg_code_length(code, p):
    '''Compute average length of the code.'''
    return sum(p[symbol] * len(codeword) for symbol, codeword in code.items())

def entropy(p):
    '''Compute entropy of a probability distribution p.'''
    return -sum(prob * math.log2(prob) for prob in p.values())

def efficiency(p, code):
    '''Calculate the coding efficiency in percentage.'''
    h = entropy(p)
    l = avg_code_length(code, p)
    return (h / l) * 100 if l > 0 else 0

def variance_code_length(code, p):
    '''Compute variance of codeword lengths.'''
    avg_len = avg_code_length(code, p)
    return sum(p[symbol] * (len(code[symbol]) - avg_len) ** 2 for symbol in p)

def redundancy(p, code):
    '''Calculate redundancy of the code.'''
    return avg_code_length(code, p) - entropy(p)



ex1 = { 'a': 0.25, 'b': 0.15, 'c': 0.05, 'd': 0.05, 'e': 0.01,'f': 0.02, 'g': 0.06, 'h': 0.09, 'i': 0.3, 'j': 0.02 }
sf_code1 = shannon_fano(ex1)
print("Shannon–Fano Code 1:", sf_code1)
print(f"Average code length for ex1: {avg_code_length(sf_code1, ex1):.4f}")
print(f"Entropy of ex1: {entropy(ex1):.4f}")
print(f"Efficiency of ex1: {efficiency(ex1, sf_code1):.2f}%")
print(f"Variance of code length for ex1: {variance_code_length(sf_code1, ex1):.4f}")
print(f"Redundancy of ex1: {redundancy(ex1, sf_code1):.4f}")
