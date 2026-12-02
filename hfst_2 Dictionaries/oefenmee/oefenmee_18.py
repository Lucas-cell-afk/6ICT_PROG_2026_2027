dambord_2D = [
    ['W', 'Z', 'W', 'Z', 'W', 'Z'],
    ['Z', 'W', 'Z', 'W', 'Z', 'W'],
    ['W', 'Z', 'W', 'Z', 'W', 'Z'],
    ['Z', 'W', 'Z', 'W', 'Z', 'W'],
    ['W', 'Z', 'W', 'Z', 'W', 'Z'],
    ['Z', 'W', 'Z', 'W', 'Z', 'W']]

vraag_rij=int(input("geef een rij: "))
vraag_kolom=int(input("geef een kolom: "))
if vraag_kolom in dambord_2D and vraag_rij in dambord_2D:
    print(f"{dambord_2D[vraag_kolom][vraag_kolom]}")
else:
    print("waarde past niet")