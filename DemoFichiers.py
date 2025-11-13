# Lecture du fichier line par ligne
with open('data/input.txt', mode='r', encoding='utf-8') as f:
    for line in f:
        print(line, end='')


# Compter les mots dans le fichier
words = {}
with open('data/input.txt', mode='r', encoding='utf-8') as f:
    for line in f:
        for w in line.split(' '):
            if w in words.keys():
                words[w] += 1
            else:
                words[w] = 1

print(words)

# Ecriture du résultat dans un nouveau fichier
with open('data/output.txt', 'a', encoding='utf-8') as f:
    for index, word in enumerate(words):
        f.write(str(index) + ', ' + str(word) + '\n')