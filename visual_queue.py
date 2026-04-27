import tkinter as tk
from collections import deque
import random

# ======================
# SETUP WINDOW
# ======================
root = tk.Tk()
root.title("QUEUE VISUAL PRO")
root.geometry("700x500")
root.configure(bg="#0f172a")

# ======================
# STYLE
# ======================
TITLE = ("Segoe UI", 16, "bold")
TEXT = ("Segoe UI", 11)
BG = "#0f172a"
CARD = "#1e293b"
ACCENT = "#38bdf8"

# ======================
# TITLE
# ======================
tk.Label(root, text="QUEUE VISUAL SIMULATION", font=TITLE,
         bg=BG, fg=ACCENT).pack(pady=10)

# ======================
# CANVAS (VISUAL)
# ======================
canvas = tk.Canvas(root, height=200, bg=CARD, highlightthickness=0)
canvas.pack(fill="x", padx=20, pady=10)

status = tk.Label(root, text="", font=TEXT, bg=BG, fg="white")
status.pack(pady=5)

speed_var = tk.IntVar(value=800)

# ======================
# DRAW QUEUE
# ======================
def draw_queue(q):
    canvas.delete("all")
    x = 20

    for item in q:
        canvas.create_rectangle(x, 80, x+80, 120, fill=ACCENT, outline="")
        canvas.create_text(x+40, 100, text=str(item), fill="black")
        x += 90

# ======================
# RESET
# ======================
def reset():
    canvas.delete("all")
    status.config(text="")

# ======================
# CASE 1: PRINTER
# ======================
def printer():
    reset()
    q = deque(["laporan", "tugas", "foto"])

    def step():
        if q:
            draw_queue(q)
            status.config(text="Mencetak: " + q.popleft())
            root.after(speed_var.get(), step)
        else:
            status.config(text="Selesai")

    step()

# ======================
# CASE 2: HOT POTATO
# ======================
def hotpotato():
    reset()
    q = deque(["Ani", "Budi", "Citra", "Dedi", "Eka"])
    num = 3

    def step():
        if len(q) > 1:
            for _ in range(num):
                q.append(q.popleft())

            keluar = q.popleft()
            draw_queue(q)
            status.config(text=f"{keluar} keluar")
            root.after(speed_var.get(), step)
        else:
            status.config(text="Pemenang: " + q[0])

    step()

# ======================
# CASE 3: RUMAH SAKIT
# ======================
def hospital():
    reset()

    # format: (priority, name)
    pq = [(3,"Budi"),(0,"Ani"),(2,"Citra"),(0,"Dedi"),(1,"Eka")]
    pq.sort()

    def step():
        if pq:
            # tampilkan nama saja
            draw_queue([x[1] for x in pq])

            name = pq.pop(0)[1]
            status.config(text="Dilayani: " + name)

            root.after(speed_var.get(), step)
        else:
            status.config(text="Selesai")

    step()

# ======================
# CASE 4: BFS
# ======================
def bfs():
    reset()
    graph = {
        "A":["B","C"],
        "B":["D","E"],
        "C":["F"],
        "D":[],
        "E":[],
        "F":[]
    }

    visited = []
    q = deque(["A"])
    visited.append("A")

    def step():
        if q:
            draw_queue(q)
            node = q.popleft()
            status.config(text="Kunjungi: " + node)

            for n in graph[node]:
                if n not in visited:
                    visited.append(n)
                    q.append(n)

            root.after(speed_var.get(), step)
        else:
            status.config(text="Selesai BFS")

    step()

# ======================
# CASE 5: BANDARA
# ======================
def airport():
    reset()
    q = deque()
    waktu = 0

    def step():
        nonlocal waktu
        if waktu < 10:
            if random.randint(1,3) == 1:
                p = f"P{waktu}"
                q.append(p)
                status.config(text="Datang: " + p)
            elif q:
                status.config(text="Dilayani: " + q.popleft())

            draw_queue(q)
            waktu += 1
            root.after(speed_var.get(), step)
        else:
            status.config(text="Selesai")

    step()

# ======================
# BUTTONS
# ======================
frame = tk.Frame(root, bg=BG)
frame.pack(pady=10)

btns = [
    ("Printer", printer),
    ("Hot Potato", hotpotato),
    ("Rumah Sakit", hospital),
    ("BFS", bfs),
    ("Bandara", airport)
]

for i, (text, cmd) in enumerate(btns):
    tk.Button(frame, text=text, command=cmd,
              bg=ACCENT, fg="black", width=12).grid(row=i//3, column=i%3, padx=5, pady=5)

# ======================
# SPEED CONTROL
# ======================
tk.Label(root, text="Speed", bg=BG, fg="white").pack()
tk.Scale(root, from_=200, to=1500, orient="horizontal",
         variable=speed_var, bg=BG, fg="white").pack()

# ======================
# RESET BUTTON
# ======================
tk.Button(root, text="Reset", command=reset, bg="#ef4444", fg="white").pack(pady=10)

root.mainloop()