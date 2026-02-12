grifinoria = 0
corvinal = 0
lufalufa = 0
sonserina = 0

# -------------------
# Pergunta 1
print("Q1) Do you like Dawn or Dusk?")
print("    1) Dawn")
print("    2) Dusk")

answer = int(input("Enter your answer (1-2): "))

if answer == 1:
    grifinoria += 1
    corvinal += 1
elif answer == 2:
    lufalufa += 1
    sonserina += 1
else:
    print("Entrada incorreta")

# -------------------
# Pergunta 2
print("\nQ2) When I’m dead, I want people to remember me as:")
print("    1) The Good")
print("    2) The Great")
print("    3) The Wise")
print("    4) The Bold")

answer = int(input("Enter your answer (1-4): "))

if answer == 1:
    lufalufa += 2
elif answer == 2:
    sonserina += 2
elif answer == 3:
    corvinal += 2
elif answer == 4:
    grifinoria += 2
else:
    print("Entrada incorreta")

# -------------------
# Pergunta 3
print("\nQ3) Which kind of instrument most pleases your ear?")
print("    1) The violin")
print("    2) The trumpet")
print("    3) The piano")
print("    4) The drum")

answer = int(input("Enter your answer (1-4): "))

if answer == 1:
    sonserina += 4
elif answer == 2:
    lufalufa += 4
elif answer == 3:
    corvinal += 4
elif answer == 4:
    grifinoria += 4
else:
    print("Entrada incorreta")

# -------------------
# Resultado final
print("\nPontuação final:")
print("Grifinória:", grifinoria)
print("Corvinal:", corvinal)
print("Lufa-Lufa:", lufalufa)
print("Sonserina:", sonserina)

# Descobrir a casa com maior pontuação
max_score = max(grifinoria, corvinal, lufalufa, sonserina)

if max_score == grifinoria:
    print("Você pertence à Grifinória!")
elif max_score == corvinal:
    print("Você pertence à Corvinal!")
elif max_score == lufalufa:
    print("Você pertence à Lufa-Lufa!")
else:
    print("Você pertence à Sonserina!")