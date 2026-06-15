import customtkinter as ctk
import cpuinfo
import psutil
import platform
import threading
import random

ctk.set_appearance_mode("dark")

app = ctk.CTk()
app.geometry("1200x700")
app.title("BEHOLDER RTX")

# ======================
# COLORS
# ======================

BG = "#09090b"
CARD = "#111827"
BLUE = "#3b82f6"
PURPLE = "#9333ea"

app.configure(fg_color=BG)

# ======================
# SIDEBAR
# ======================

sidebar = ctk.CTkFrame(
    app,
    width=220,
    corner_radius=0,
    fg_color="#0f172a"
)

sidebar.pack(side="left", fill="y")

logo = ctk.CTkLabel(
    sidebar,
    text="BEHOLDER",
    font=("Arial",32,"bold")
)

logo.pack(pady=40)

# ======================
# MAIN
# ======================

main = ctk.CTkFrame(
    app,
    fg_color=BG
)

main.pack(
    side="right",
    fill="both",
    expand=True
)

title = ctk.CTkLabel(
    main,
    text="RTX OPTIMIZER",
    font=("Arial",40,"bold")
)

title.pack(pady=30)

# ======================
# HARDWARE
# ======================

cpu = cpuinfo.get_cpu_info()["brand_raw"]

gpu = platform.processor()

ram = round(
    psutil.virtual_memory().total / (1024**3)
)

hardware_frame = ctk.CTkFrame(
    main,
    width=900,
    height=220,
    fg_color=CARD,
    corner_radius=25
)

hardware_frame.pack(pady=20)

cpu_label = ctk.CTkLabel(
    hardware_frame,
    text=f"CPU: {cpu}",
    font=("Arial",20)
)

cpu_label.pack(pady=20)

gpu_label = ctk.CTkLabel(
    hardware_frame,
    text=f"GPU: {gpu}",
    font=("Arial",20)
)

gpu_label.pack(pady=10)

ram_label = ctk.CTkLabel(
    hardware_frame,
    text=f"RAM: {ram} GB",
    font=("Arial",20)
)

ram_label.pack(pady=10)

# ======================
# OPTIMIZER
# ======================

status = ctk.CTkLabel(
    main,
    text="STATUS: READY",
    font=("Arial",18)
)

status.pack(pady=20)

def fps_boost():

    status.configure(
        text="STATUS: OPTIMIZING..."
    )

    app.after(
        3000,
        lambda: status.configure(
            text="STATUS: FPS BOOST APPLIED"
        )
    )

boost_btn = ctk.CTkButton(
    main,
    text="ENABLE FPS BOOST",
    width=260,
    height=60,
    corner_radius=20,
    fg_color=BLUE,
    hover_color=PURPLE,
    command=fps_boost
)

boost_btn.pack(pady=25)

# ======================
# PARTICLES
# ======================

canvas = ctk.CTkCanvas(
    main,
    width=900,
    height=150,
    bg=BG,
    highlightthickness=0
)

canvas.pack()

particles = []

for i in range(50):

    x = random.randint(0,900)
    y = random.randint(0,150)

    size = random.randint(2,5)

    particle = canvas.create_oval(
        x,
        y,
        x+size,
        y+size,
        fill="#3b82f6",
        outline=""
    )

    particles.append((particle,size))

def animate():

    for particle,size in particles:

        canvas.move(
            particle,
            random.uniform(-1,1),
            random.uniform(-1,1)
        )

    app.after(50,animate)

animate()

app.mainloop()