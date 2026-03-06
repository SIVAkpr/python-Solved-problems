def freq_count(s):
    freq = {}
    for ch in s:
        if ch in freq:
            freq[ch] += 1
        else:
            freq[ch] = 1
    return freq

def sort_by_freq(freq):
    items = [[k, v] for k, v in freq.items()]
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            if items[i][1] < items[j][1]:
                items[i], items[j] = items[j], items[i]
    return items

def shannon_fano(items, code_map, code):
    if len(items) == 1:
        code_map[items[0][0]] = code
        return
    total = sum([item[1] for item in items])
    half = total / 2
    split_index = 0
    acc = 0
    for i in range(len(items)):
        acc += items[i][1]
        if acc >= half:
            split_index = i + 1
            break
    left = items[:split_index]
    right = items[split_index:]
    shannon_fano(left, code_map, code + "0")
    shannon_fano(right, code_map, code + "1")

# Main
"siva"
text = "data communication"
freq = freq_count(text)
sorted_items = sort_by_freq(freq)
code_map = {}
shannon_fano(sorted_items, code_map, "")
encoded = ""
for ch in text:
    encoded += code_map[ch]

print("Shannon-Fano Codes:", code_map)
print("Encoded Text:", encoded)




