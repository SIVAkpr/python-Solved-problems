import math
from heapq import heappop, heappush

# Input probabilities as a space-separated string
probabilities = list(map(float, input("Enter probabilities: ").split()))
if sum(probabilities) != 1:
    print("Total probability is not equal to 1")
else:
    # Create a priority queue for Huffman tree construction
    heap = [[weight] for weight in sorted(probabilities)]
    huffman_list = []

    while len(heap) > 1:
        left, right = heappop(heap), heappop(heap)
        combined = round(left[0] + right[0], 4)
        huffman_list.append(left + right)
        heappush(heap, [combined])

    huffman_list.append([1])  # Append final node

    def get_code(data, direction):
        code = ""
        for i in range(len(huffman_list) - 1):
            code += "1" if direction == 0 else "0"
            sum_val = huffman_list[i][0] + huffman_list[i][1]
            direction = next((j for j in range(len(huffman_list[i + 1]) - 1, -1, -1) if round(sum_val, 2) == huffman_list[i + 1][j]), direction)
        return code[::-1]

    codes = [get_code(prob, i) for i, prob in enumerate(probabilities)]
    print("Equivalent code words:", codes)

    L = round(sum(len(code) * prob for code, prob in zip(codes, probabilities)), 4)
    H = round(sum(prob * math.log2(1 / prob) for prob in probabilities), 4)
    efficiency = round(H / L, 4)
    var = round(sum(prob * ((len(code) - L) ** 2) for code, prob in zip(codes, probabilities)), 3)
    R = round(1 - efficiency, 3)

    print(f"L: {L}\nH: {H}\nEfficiency: {efficiency}\nVariance: {var}\nRedundancy: {R}%")
    print("Code words with probabilities:")
    for prob, code in zip(probabilities, codes):
        print(f"Probability {prob}: Code word {code}")
