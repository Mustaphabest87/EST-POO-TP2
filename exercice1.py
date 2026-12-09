class Livre:
    pass#uneclassevide,pourcommencer
l1=Livre()
l1.titre="LaBoiteamerveilles" 
l1.auteur="Sefrioui" 
l1.annee=1954

l2=Livre()
l2.titre="LePassesimple"
l2.auteur="Chraibi"

#l'anneedel2aeteoubliee!
print(f"{l1.titre}-{l1.auteur}({l1.annee})")
print(f"{l2.titre}-{l2.auteur}({l2.annee})")
