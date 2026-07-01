def royxatda_bormi(royxat, element):
    if len(royxat) == 0:
        return False

    if royxat[0] == element:
        return True

    return royxatda_bormi(royxat[1:], element)

a = [3, 7, 1, 9]

print(royxatda_bormi(a, 7))
print(royxatda_bormi(a, 5))