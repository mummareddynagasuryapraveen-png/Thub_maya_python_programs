avg, W1, W2 = map(int, input().split())
total_weight = avg * 3
W3 = total_weight - (W1 + W2)
print(W3)
