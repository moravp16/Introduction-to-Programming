# Zeptám se uživatele na jméno
name = input("Zadej své jméno: ")

# Uživatel si vybere styl pozdravu
style = input("Vyber pozdrav (1 = neformální, 2 = formální): ")

# Podle volby sestavím pozdrav
if style == "2":
    greeting = f"Dobrý den, {name}."
else:
    # Pro 1 i jakýkoli jiný vstup použiju neformální pozdrav
    greeting = f"Čau, {name}!"

# Vypíšu pozdrav
print(greeting)