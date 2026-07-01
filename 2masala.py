def royxat_max(royxat):
    if len(royxat) == 1:
        return royxat[0]
    
    max = royxat_max(royxat[1:])
    if royxat[0] > max:
        return royxat[0]
    else:
        return max

royxat = [4,9,2,7]

print("Eng katta element: ",royxat_max(royxat))