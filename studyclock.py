import tkinter as tk
import time
import threading

# ---------- CONFIGURATION ----------
WORK_TIME = 25 * 60   # 25 minutes de travail
BREAK_TIME = 5 * 60   # 5 minutes de pause

# ---------- FONCTIONS ----------
def update_clock():
    """Met à jour l'heure en direct chaque seconde."""
    current_time = time.strftime("%H:%M:%S")
    clock_label.config(text=current_time)
    clock_label.after(1000, update_clock)  # rappelle cette fonction toutes les 1 sec

def start_pomodoro():
    """Lance une session Pomodoro (travail puis pause)."""
    start_button.config(state="disabled")  # désactive le bouton pendant le timer
    status_label.config(text="Let's keep workin! ✨🦋💗", fg="#4a148c")
    threading.Thread(target=run_timer, args=(WORK_TIME, BREAK_TIME), daemon=True).start()

def run_timer(work_duration, break_duration):
    """Exécute le compte à rebours travail puis pause sans bloquer Tkinter."""
    countdown(work_duration, "Let's keep workin! ✨🦋💗", "#4a148c")
    countdown(break_duration, "Break ☕✨", "#6a1b9a")
    status_label.config(text="U've done a great work! ✨💗🦋", fg="#d81b60")
    start_button.config(state="normal")  # réactive le bouton

def countdown(duration, status_text, color):
    """Compte à rebours pour la durée donnée."""
    for remaining in range(duration, -1, -1):
        mins, secs = divmod(remaining, 60)
        timer_label.config(text=f"{mins:02d}:{secs:02d}")
        status_label.config(text=status_text, fg=color)
        time.sleep(1)

# ---------- INTERFACE ----------
root = tk.Tk()
root.title("Study Time 💗🦋")
root.geometry("400x250")
root.config(bg="#ffe4ec")  # rose pastel

font_name = "Comic Sans MS"

# Label pour l'heure
clock_label = tk.Label(root, text="", font=(font_name, 28),
                       bg="#ffe4ec", fg="#6a1b9a")
clock_label.pack(pady=10)

# Label pour le timer
timer_label = tk.Label(root, text="00:00", font=(font_name, 24),
                       bg="#ffe4ec", fg="#ad1457")
timer_label.pack(pady=5)

# Label pour le statut (travail/pause)
status_label = tk.Label(root, text="Ready to start ✨",
                        font=(font_name, 16), bg="#ffe4ec", fg="#4a148c")
status_label.pack(pady=5)

# Bouton pour démarrer le Pomodoro
start_button = tk.Button(root, text="Head in books! 📚✨",
                         command=start_pomodoro,
                         bg="white", fg="#d81b60",
                         font=(font_name, 14, "bold"))
start_button.pack(pady=15)

# Lancer l'horloge en direct
update_clock()

# Boucle Tkinter
root.mainloop()

