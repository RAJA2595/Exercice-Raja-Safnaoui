phrase = input("Entrez une phrase : ").lower()

voyelles = "aeiouy"
nb_voyelles = 0
nb_consonnes = 0

for c in phrase:
    if c.isalpha():
        if c in voyelles:
            nb_voyelles += 1
        else:
            nb_consonnes += 1

print("Voyelles :", nb_voyelles)
print("Consonnes :", nb_consonnes)
