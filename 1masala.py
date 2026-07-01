def juft_sonlar_yigindisi(n):
    if n == 0:
        return 0
    
    return n + juft_sonlar_yigindisi(n-2)

n = int(input("Sonni kiriting: "))

print("1 dan n gacha juft sonlar yig'indisi: ", juft_sonlar_yigindisi(n))
