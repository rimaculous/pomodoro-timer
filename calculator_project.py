# Simple calculator program in Python designing app
import tkinter as tk

# Création de la fenêtre principale
fenetre = tk.Tk()
fenetre.title("🐾 Calculatrice Mignonne 🐾")
fenetre.geometry("300x400")
fenetre.configure(bg="#ffe6f0")  # fond rose clair 🌸

# Champ d'affichage
affichage = tk.Entry(fenetre, font=("Comic Sans MS", 18), borderwidth=5, relief="ridge", justify="right")
affichage.pack(pady=20, fill="x", padx=10)

# Fonction pour insérer les chiffres et opérateurs
def ajouter(valeur):
    affichage.insert(tk.END, valeur)

# Fonction pour calculer
def calculer():
    try:
        resultat = eval(affichage.get())
        affichage.delete(0, tk.END)
        affichage.insert(0, resultat)
    except:
        affichage.delete(0, tk.END)
        affichage.insert(0, "Erreur 😿")

# Fonction pour effacer
def effacer():
    affichage.delete(0, tk.END)

# Cadre pour les boutons
cadre = tk.Frame(fenetre, bg="#ffe6f0")
cadre.pack()

# Boutons chiffres & opérateurs
boutons = [
    ("7","8","9","/"),
    ("4","5","6","*"),
    ("1","2","3","-"),
    ("0",".","=","+")
]

for ligne in boutons:
    ligne_frame = tk.Frame(cadre, bg="#ffe6f0")
    ligne_frame.pack()
    for texte in ligne:
        if texte == "=":
            b = tk.Button(ligne_frame, text=texte, font=("Arial", 16), width=5, height=2, 
                          bg="#ffb3d9", command=calculer)
        else:
            b = tk.Button(ligne_frame, text=texte, font=("Arial", 16), width=5, height=2,
                          bg="#ffcce6", command=lambda val=texte: ajouter(val))
        b.pack(side="left", padx=2, pady=2)

# Bouton effacer
btn_clear = tk.Button(fenetre, text="Effacer ❌", font=("Arial", 14), bg="#ff99cc", command=effacer)
btn_clear.pack(pady=10)

fenetre.mainloop()
# Note: This code creates a simple calculator with a cute pink theme using Tkinter.
#calcul python project✨🦋
print("Bienvenue dans le calculateur!")
#nombre à calculer
a=float(input("Entrez le premier nombre: "))
b=float(input("Entrez le deuxième nombre: "))
#opération à faire
print("Choisissez l'opération:'+, '-', '*', '/'")
opération=input("Entrez l'opération: ")
#résultats:
if opération=='+':
  print("le résultat magique est :",a+b)
elif opération=='-':
  print("le résultat magique est :",a-b)
elif opération=='*':
  print("le résultat magique est",a*b)
elif opération=='/':
  print("le résultat magique est :",a/b)
else:
  print("Opération invalide!")
