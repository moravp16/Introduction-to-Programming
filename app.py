# app.py – validace jména spojená s výběrem stylu z části 3
name = input("Jak se jmenuješ? ")
while name == "":
    name = input("Jak se jmenuješ? ")
    if name == "":
        print("Chyba: jméno nesmí být prázdné.")
style = input("Formální pozdrav? (a/n) ")
if style == "a":
    greeting = "Dobrý den, " + name + "."
else:
    greeting = "Čau, " + name + "!"
print(greeting)