import tkinter as tk
fenetre=tk.Tk()
fenetre.title("Journal Secret")
fenetre.geometry("400x400")
fenetre.config(bg="#534D4D")
label=tk.Label(
    fenetre,
    text="do u wanna play with me?",
    font=("#850505",25),
    bg="#534D4D",
)
label.pack(pady=20)
fenetre.resizable(False,False)