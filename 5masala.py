def sonlar_kopaytmasi(royxat):
    if len(royxat) == 1:
        return royxat[0]
    
    return royxat[0] * sonlar_kopaytmasi(royxat[1:])

royxat = [2,3,5,9]

print("Kopaytma: ", sonlar_kopaytmasi(royxat))