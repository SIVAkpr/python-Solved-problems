import math

# Input probabilities as a space-separated string
List = input("Enter probabilities: ").split()
List = list(map(float, List))
List.sort()  # Ascending order

code = []  # For storing code of individual probability
prob = List
Temp = List
code_append = ""
code_rev = ""
pos = 0
Huffman_List = []
total = 0

for i in range(0, len(List)):
    total = total + List[i]

if total != 1:
    print("Total probability is not equal to 1")
else:
    while len(Temp) >= 2 and total == 1:
        List = []
        Sum = Temp[0] + Temp[1]  # Adding last two elements in case of decreasing order
        Sum = round(Sum, 4)
        Huffman_List.append(Temp)

        for j in range(2, len(Temp)):  # Deleting last two elements (i.e., first two) of list
            List.append(Temp[j])

        Temp = List

        if len(Temp) == 0:
            Temp.append(Sum)
        else:
            for j in range(0, len(Temp)):
                if Sum < Temp[j]:
                    pos = j
                    Temp.insert(pos, Sum)
                    break
            if Sum >= Temp[len(Temp) - 1]:  # Checking with last element
                Temp.append(Sum)

    if total == 1:
        Huffman_List.append([1])  # As the while loop executes till len(Temp) is greater than 2 at final we reach a situation where Temp will be empty
        # and w.k.t total probability will be 1, so 1 is appended

    print("Huffman List:", Huffman_List)

    def Get_code(data, d):
        code_append = ""
        direction = d
        Sum = data
        for i in range(0, len(Huffman_List) - 1):
            if direction == 0:
                code_append = code_append + "1"
                Sum = Huffman_List[i][0] + Huffman_List[i][1]
                for j in range(len(Huffman_List[i + 1]) - 1, -1, -1):
                    if round(Sum, 2) == Huffman_List[i + 1][j]:
                        direction = j
                        break
            elif direction == 1:
                code_append = code_append + "0"
                Sum = Huffman_List[i][0] + Huffman_List[i][1]
                for j in range(len(Huffman_List[i + 1]) - 1, -1, -1):
                    if round(Sum, 2) == Huffman_List[i + 1][j]:
                        direction = j
                        break
            elif direction > 1:
                last = Huffman_List[i][0] + Huffman_List[i][1]
                if Sum <= last:
                    direction = direction - 2
                elif Sum > last:
                    direction = direction - 1

        code_rev = ""
        code_rev = code_append[::-1]
        code.append(code_rev)

    if total == 1:
        for i in range(0, len(prob)):
            Get_code(prob[i], i)

        print("Equivalent code words:", code)

        L = 0
        for i in range(0, len(code)):
            L = L + (len(code[i]) * prob[i])
        L = round(L, 4)
        print("L:", L)

        H = 0
        for i in range(0, len(code)):
            H = H + (prob[i] * math.log2(1 / prob[i]))
        H = round(H, 4)
        print("H:", H)

        efficiency = round(H / L, 4)
        print("Efficiency:", efficiency)

        var = 0
        for i in range(0, len(code)):
            var = var + (prob[i] * ((len(code[i]) - L) ** 2))
        var = round(var, 3)
        print("Variance:", var)

        R = 1 - efficiency
        print("Redundancy:", round(R, 3), "%")

        # Print code words with their corresponding probabilities
        print("Code words with probabilities:")
        for i in range(0, len(code)):
            print(f"Probability {prob[i]}: Code word {code[i]}")
