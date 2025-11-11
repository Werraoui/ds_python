liste1 = [12,15,13,16,18]

nouvelle_note = 17
liste1.append(nouvelle_note)

S = liste1[0]+liste1[1]+liste1[2]+liste1[3]+liste1[4]

M = S / len(liste1)
print(f"la moyenne est {M} ")
print(f"le max est {max(liste1)} ")
print(f"le min est {min(liste1)} ")

liste1.remove(12)
liste1.sort()
print(liste1)