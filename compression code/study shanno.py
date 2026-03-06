##def huffman(p):
##    assert (sum(p.values())==1.0)
##    if (len(p)==2):
##        return dict(zip(p.keys(),['0','1']))
##    p_prime = p.copy()
##    a1, a2 = lowestt_prob_pair(p)
##    p1, p2= p_prime.pop(a1), p_prime.pop(a2)
##    
##    p_prime[a1+a2]=p1 + p2
##
##    c = huffman(p_prime)
##    ca1a2 = c.pop(a1 + a2)
##    c[a1], c[a2] = ca1a2 + '0', ca1a2 + '1'
##
##    return c
##def lowestt_prob_pair(p):
##    assert(len(p)>=2)
##    sorted_p =sorted(p.items(),key=lambda item:item[1])
##    return sorted_p[0][0],sorted_p[1][0]
##
##
##a = { 'a': 0.25, 'b': 0.25, 'c': 0.2, 'd': 0.15, 'e': 0.15 }
##ans=huffman(a)
##import math
##








##import math
##def shanno_fanno(p):
##    sorted_symbols=sorted(p.items(), key=lambda item:item[1], reverse=True)
##    return shanno_fanno_recrusive(sorted_symbols)
##def shanno_fanno_recrusive(symbols, prefix=''):
##    if len(symbols)==1:
##        return {symbols[0][0]: prefix}
##    total = sum(prob for _, prob in symbols)
##    acc=0
##    split_index=0
##    for i,(_, prob) in enumerate(symbols):
##        acc+=prob
##        if acc>= total/2:
##            split_index=i+1
##            break
##    left=shanno_fanno_recrusive(symbols[:split_index],prefix + '0')
##    right=shanno_fanno_recrusive(symbols[split_index:],prefix + '1')
##
##    return {**left,**right}
##
##def avg_code_length(code,p):
##    return sum(p[symbols] * len(codeword) for symbols,codeword in code.items())
##def entropy(p):
##    return -sum(prob * math.log2(prob) for prob in p.values())
##def efficiency(p,code):
##    h=entropy(p)
##    l=avg_code_length(code,p)
##    return (h/l)*100 if l>0 else 0
##def variance_code_length(code,p):
##    avg_len=avg_code_length(code,p)
##    return sum(p[symbol]*(len(code[symbol])-avg_len)**2 for symbol in p)
##def redundancy(p,code):
##    return avg_code_length(code,p) - entropy(p)
##
##exp1={'a': 0.25,'b':0.15,'c':0.05,'d':0.05,'e':0.01,'f':0.02,'g':0.06,'h':0.09,'j':0.3,'i':0.02}
##    
##sf=shanno_fanno(exp1)
##print(sf)
##print(avg_code_length(sf,exp1))
##print(entropy(exp1))
##print(efficiency(exp1,sf))
##print(variance_code_length(sf,exp1))
##print(redundancy(exp1,sf))



##
##import math
##def shanno_fano(p):
##    sorted_symbols=sorted(p.items(),key=lambda item :item[1],reverse=True)
##    return shanno_fanno_recrusivie(sorted_symbols)
##def shanno_fanno_recrusivie(symbols,prefix=''):
##    if len(symbols)==1:
##        return {symbols[0][0]:prefix}
##    total=sum(prob for _, prob in symbols)
##    acc=0
##    split_index=0
##    for i, (_,prob) in enumerate(symbols):
##        acc+=prob
##        if acc>= total/2:
##            split_index=i+1
##            break
##    left=shanno_fanno_recrusivie(symbols[:split_index],prefix + '0')
##    right=shanno_fanno_recrusivie(symbols[split_index:],prefix + '1')
##    return {**left,**right}
##def avg_code_length(code,p):
##    return sum(p[symbol]*len(codeword) for symbol,codeword in code.items())
##def entropy(p):
##    return -sum(prob* math.log2(prob) for prob in p.values())
##def efficiency(p,code):
##    h=entropy(p)
##    l=avg_code_length(code,p)
##    return (h/l)*100 if l>0 else o
##def variance(code,p):
##    avg_len=avg_code_length(code,p)
##    return sum(p[symbol] * (len(code[symbol]) - avg_len)**2 for symbol in p)
##def redundancy(p):
##    return 1- entropy(p)

##
##a = { 'a': 0.25, 'b': 0.15, 'c': 0.05, 'd': 0.05, 'e': 0.01,'f': 0.02, 'g': 0.06, 'h': 0.09, 'i': 0.3, 'j': 0.02 }
##ans=shanno_fano(a)
##print(ans)
##print(avg_code_length(ans,a))
##print(entropy(a))
##print(f"{efficiency(a,ans):.4f}")
##print(variance(ans,a))
##print(redundancy(a))

