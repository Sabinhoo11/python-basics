etudiants = ['ahemed','youssef','amine','hamza','mohamed']
note = [10,12,15,18,20]
age = [20,22,19,21,18]
print(etudiants)
def function (age,etudiants):
 for j, etudiant in enumerate(etudiants):
    if age[j] > 20:  
        print(etudiant)

def moyenne(note):
    total = sum(note)
    moyenne = total / len(note)
    return moyenne
print(moyenne(note))

def function1(note,etudiants,age):
    for i,etudiant in enumerate(etudiants):
        print(etudiants[i],'age:', age[i], 'note:', note[i], 'moyenne:', moyenne(note))
function1(note,etudiants,age)   