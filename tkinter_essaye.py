import tkinter as tk
fenetre = tk.Tk()
fenetre.title("un ami")
fenetre.geometry("300x300")
fenetre.configure(background='black')
label = tk.Label(fenetre, text="veut-tu jouer avec moi ?",font=("comic sans MS",20) , bg='black', fg='red')
label.pack(pady=20)
fenetre.resizable(False, False)
#fonction qui sera appeler quand on clique sur le bouton oui
def repondre_oui():
    label.config(text="super !")
#créer un bouton oui
bouton_oui = tk.Button(fenetre, text="oui", font=("comic sans MS",15), bg='green', fg='white', command=repondre_oui)
bouton_oui.pack(pady=10)
fenetre.mainloop()