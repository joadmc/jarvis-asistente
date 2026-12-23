#!/usr/bin/env python3
# Jarvis de Joad - ventana v26. Todo sigue corriendo en tu PC, nada sale a internet.
import os, sys, math, time, threading, queue, tkinter as tk, tkinter.font as tkfont
sys.path.insert(0, os.path.expanduser("~/jarvis"))
import jarvis as J

FONDO, PANEL, PANEL2, BORDE = "#0b0916", "#141127", "#1c1836", "#2a2550"
MORADO, MORADO2, CIAN, AMBAR, VERDE = "#a855f7", "#7e22ce", "#22d3ee", "#f59e0b", "#34d399"
GRIS, BLANCO, BURBUJA_TU, BURBUJA_J = "#8b87a8", "#ece9ff", "#0f3b47", "#2b1a4a"
GEOM = os.path.expanduser("~/jarvis/ventana.txt")

lineas, estados = queue.Queue(), queue.Queue()
class Salida:
    def write(self, s):
        for l in s.splitlines():
            if l.strip(): lineas.put(l.strip())
    def flush(self): pass
sys.stdout = Salida(); sys.stderr = open(os.devnull, "w")
J.estado = lambda e: estados.put(e)

v = tk.Tk(); v.title("Jarvis"); v.configure(bg=FONDO); v.minsize(420, 560)
try: v.geometry(open(GEOM).read().strip())
except Exception: v.geometry("500x720")
try: v.iconphoto(True, tk.PhotoImage(file=os.path.expanduser("~/jarvis/icono.png")))
except Exception: pass
familias = set(tkfont.families())
LETRA = next((f for f in ("Ubuntu", "Noto Sans", "Cantarell", "DejaVu Sans") if f in familias), "Sans")
def F(t, peso="normal"): return (LETRA, t, peso)

# ---------- Cabecera ----------
cab = tk.Frame(v, bg=FONDO); cab.pack(fill="x", padx=18, pady=(14, 0))
tk.Label(cab, text="J A R V I S", font=F(20, "bold"), fg=MORADO, bg=FONDO).pack(side="left")
tk.Label(cab, text="  v26 · local", font=F(9), fg=GRIS, bg=FONDO).pack(side="left", pady=(8, 0))
stats = tk.Frame(v, bg=FONDO); stats.pack(fill="x", padx=18, pady=(6, 0))
def chip(padre, texto):
    l = tk.Label(padre, text=texto, font=F(9, "bold"), fg=BLANCO, bg=PANEL2, padx=9, pady=3); l.pack(side="left", padx=(0, 6)); return l
chip_ram, chip_cpu, chip_disco = chip(stats, "RAM …"), chip(stats, "CPU …"), chip(stats, "Disco …")

# ---------- Orbe animado ----------
TAM = 150
lienzo = tk.Canvas(v, width=TAM, height=TAM, bg=FONDO, highlightthickness=0); lienzo.pack(pady=(6, 0))
C = TAM / 2
halos = [lienzo.create_oval(0, 0, 0, 0, outline="", width=2) for _ in range(3)]
aro = lienzo.create_oval(C - 46, C - 46, C + 46, C + 46, outline=MORADO, width=3)
arco = lienzo.create_arc(C - 56, C - 56, C + 56, C + 56, start=0, extent=0, style="arc", outline=AMBAR, width=3)
nucleo = lienzo.create_oval(C - 24, C - 24, C + 24, C + 24, fill=MORADO, outline="")
barras = [lienzo.create_line(0, 0, 0, 0, fill=MORADO, width=4, capstyle="round") for _ in range(7)]
txt_estado = tk.Label(v, text="Arrancando…", font=F(12, "bold"), fg=BLANCO, bg=FONDO); txt_estado.pack()
txt_ayuda = tk.Label(v, text="Di «Jarvis» y lo que necesites, o escríbelo abajo", font=F(9), fg=GRIS, bg=FONDO); txt_ayuda.pack()

# ---------- Acciones rápidas ----------
rapidas = tk.Frame(v, bg=FONDO); rapidas.pack(fill="x", padx=14, pady=(10, 0))
def mandar(texto):
    J._ULTIMA_VOZ[0] = None; J.COLA.put(texto)
def boton(padre, texto, cmd, bg=PANEL2, fg=BLANCO, hover=BORDE, **kw):
    b = tk.Label(padre, text=texto, font=F(10, "bold"), fg=fg, bg=bg, padx=10, pady=6, cursor="hand2", **kw)
    b.bind("<Button-1>", lambda e: cmd()); b.bind("<Enter>", lambda e: b.config(bg=hover)); b.bind("<Leave>", lambda e: b.config(bg=b._bg))
    b._bg = bg; return b
for i, (t, orden) in enumerate([("☀ Buenos días", "buenos días"), ("⛏ Minecraft", "abre minecraft"),
                                ("⏭ Siguiente", "siguiente canción"), ("▣ Mi PC", "cómo está mi pc"), ("◉ Captura", "toma captura")]):
    boton(rapidas, t, lambda o=orden: mandar(o)).grid(row=0, column=i, padx=3, sticky="ew")
    rapidas.grid_columnconfigure(i, weight=1)

tk.Label(v, text="Enter enviar · Esc callar · Ctrl+M micrófono · ↑ repetir lo último", font=F(8), fg=GRIS, bg=FONDO).pack(side="bottom", pady=(0, 10))
# ---------- Barra de abajo ----------
abajo = tk.Frame(v, bg=FONDO); abajo.pack(side="bottom", fill="x", padx=16, pady=(0, 6))
mic_btn = boton(abajo, "● Mic", lambda: mic(), bg=MORADO, hover=MORADO2); mic_btn.pack(side="left", padx=(0, 8))
marco = tk.Frame(abajo, bg=PANEL2, highlightthickness=1, highlightbackground=BORDE, highlightcolor=MORADO)
marco.pack(side="left", fill="x", expand=True)
entrada = tk.Entry(marco, font=F(12), bg=PANEL2, fg=BLANCO, insertbackground=BLANCO, bd=0, highlightthickness=0)
entrada.pack(fill="x", padx=10, ipady=9)
callar_btn = boton(abajo, "■ Callar", lambda: callar(), bg=PANEL2, hover="#7f1d1d"); callar_btn.pack(side="left", padx=(8, 0))
enviar_btn = boton(abajo, "Enviar", lambda: enviar(), bg=MORADO, hover=MORADO2); enviar_btn.pack(side="left", padx=(8, 0))

# ---------- Conversación ----------
caja = tk.Frame(v, bg=PANEL, highlightthickness=1, highlightbackground=BORDE, highlightcolor=BORDE); caja.pack(fill="both", expand=True, padx=16, pady=10)
log = tk.Text(caja, bg=PANEL, fg=BLANCO, font=F(11), wrap="word", bd=0, padx=10, pady=10, state="disabled", cursor="arrow")
barra = tk.Scrollbar(caja, command=log.yview, bg=PANEL, troughcolor=PANEL, bd=0, width=8); log.config(yscrollcommand=barra.set)
barra.pack(side="right", fill="y"); log.pack(fill="both", expand=True)
log.tag_config("tu", background=BURBUJA_TU, foreground="#cffafe", lmargin1=90, lmargin2=90, rmargin=6, spacing1=8, spacing3=2, justify="right")
log.tag_config("jarvis", background=BURBUJA_J, foreground=BLANCO, lmargin1=6, lmargin2=6, rmargin=90, spacing1=8, spacing3=2)
log.tag_config("quien_tu", foreground=CIAN, font=F(8, "bold"), justify="right", spacing1=10, rmargin=6)
log.tag_config("quien_j", foreground=MORADO, font=F(8, "bold"), spacing1=10, lmargin1=6)
log.tag_config("gris", foreground=GRIS, font=F(9, "italic"), justify="center", spacing1=6)

def agregar(l):
    hora = time.strftime("%H:%M")
    log.config(state="normal")
    if l.startswith("Tú"):
        txt = l.split(":", 1)[1].strip() if ":" in l else l
        log.insert("end", f"Tú{' (escrito)' if 'escrito' in l[:14] else ''} · {hora}\n", "quien_tu")
        log.insert("end", f" {txt} \n", "tu")
    elif l.startswith("Jarvis:"):
        log.insert("end", f"Jarvis · {hora}\n", "quien_j"); log.insert("end", f" {l[7:].strip()} \n", "jarvis")
    else:
        log.insert("end", l.strip("()") + "\n", "gris")
    if int(log.index("end-1c").split(".")[0]) > 1500: log.delete("1.0", "200.0")
    log.see("end"); log.config(state="disabled")

AYUDA = "Escribe una orden…"
def _placeholder(on):
    if on and not entrada.get(): entrada.insert(0, AYUDA); entrada.config(fg=GRIS)
    elif not on and entrada.get() == AYUDA: entrada.delete(0, "end"); entrada.config(fg=BLANCO)
entrada.bind("<FocusIn>", lambda e: _placeholder(False)); entrada.bind("<FocusOut>", lambda e: _placeholder(True)); _placeholder(True)

historial, pos = [], [0]
def enviar(_=None):
    t = entrada.get().strip()
    if t and t != AYUDA:
        mandar(t); historial.append(t); pos[0] = len(historial); entrada.delete(0, "end")
def mover_hist(d):
    if not historial: return
    pos[0] = max(0, min(len(historial), pos[0] + d)); entrada.delete(0, "end")
    if pos[0] < len(historial): entrada.insert(0, historial[pos[0]])
entrada.bind("<Return>", enviar); entrada.bind("<Up>", lambda e: mover_hist(-1)); entrada.bind("<Down>", lambda e: mover_hist(1))

def mic(_=None):
    J.MIC_ON[0] = not J.MIC_ON[0]
    on = J.MIC_ON[0]; mic_btn._bg = MORADO if on else "#3f3a5a"
    mic_btn.config(text="● Mic" if on else "○ Mic", bg=mic_btn._bg)
    if not on: estados.put("mudo")
def callar(_=None):
    if getattr(J, "callar", None) and J.callar(): agregar("(lo callaste)")
v.bind("<Escape>", callar); v.bind("<Control-m>", mic); v.bind("<Control-M>", mic)

# ---------- Animación y estado ----------
ESTADOS = {"escucha": ("Escuchando…", CIAN), "piensa": ("Pensando…", AMBAR),
           "habla": ("Hablando… (Esc para callarlo)", MORADO), "mudo": ("Micrófono apagado · puedes escribir", GRIS)}
actual = ["escucha"]; t0 = time.time()
def mezclar(c, a):   # aclara/oscurece un color hacia el fondo para el brillo
    c = c.lstrip("#"); f = FONDO.lstrip("#")
    return "#" + "".join(f"{int(int(f[i:i+2],16)*(1-a) + int(c[i:i+2],16)*a):02x}" for i in (0, 2, 4))
def animar():
    t = time.time() - t0; e = actual[0]; color = ESTADOS.get(e, ("", MORADO))[1]
    lienzo.itemconfig(aro, outline=color)
    for i, h in enumerate(halos):           # ondas que salen del centro
        f = ((t * 0.6 + i / 3) % 1) if e in ("escucha", "habla") else 0.25
        r = 46 + f * 26; lienzo.coords(h, C - r, C - r, C + r, C + r)
        lienzo.itemconfig(h, outline=mezclar(color, (1 - f) * (0.7 if e != "mudo" else 0.15)))
    if e == "piensa":
        lienzo.itemconfig(arco, start=(t * 360) % 360, extent=100, outline=AMBAR)
    else:
        lienzo.itemconfig(arco, extent=0)
    if e == "habla":
        lienzo.itemconfig(nucleo, fill=mezclar(color, 0.25))
        for i, b in enumerate(barras):
            x = C - 24 + i * 8; a = 6 + abs(math.sin(t * 9 + i * 1.3)) * 14
            lienzo.coords(b, x, C - a, x, C + a); lienzo.itemconfig(b, fill=color, state="normal")
    else:
        for b in barras: lienzo.itemconfig(b, state="hidden")
        r = 22 + (math.sin(t * 3) * 3 if e == "escucha" else 0)
        lienzo.coords(nucleo, C - r, C - r, C + r, C + r); lienzo.itemconfig(nucleo, fill=color)
    v.after(40, animar)

def refrescar():
    while not lineas.empty(): agregar(lineas.get())
    e = None
    while not estados.empty(): e = estados.get()
    if e in ESTADOS:
        if not J.MIC_ON[0] and e == "escucha": e = "mudo"
        actual[0] = e; t, c = ESTADOS[e]; txt_estado.config(text=t, fg=c)
        callar_btn.config(fg=BLANCO if e == "habla" else GRIS)
    v.after(80, refrescar)

_cpu = [None]
def medir():
    try:
        m = {l.split(":")[0]: int(l.split()[1]) for l in open("/proc/meminfo")}
        usada, total = (m["MemTotal"] - m["MemAvailable"]) / 1048576, m["MemTotal"] / 1048576
        chip_ram.config(text=f"RAM {usada:.1f}/{total:.0f} GB", fg=AMBAR if usada / total > 0.85 else BLANCO)
        c = [int(x) for x in open("/proc/stat").readline().split()[1:8]]; tot, ocio = sum(c), c[3] + c[4]
        if _cpu[0]:
            pct = 100 * (1 - (ocio - _cpu[0][1]) / max(1, tot - _cpu[0][0])); chip_cpu.config(text=f"CPU {pct:.0f}%", fg=AMBAR if pct > 85 else BLANCO)
        _cpu[0] = (tot, ocio)
        import shutil; chip_disco.config(text=f"Disco libre {shutil.disk_usage(os.path.expanduser('~')).free / 1e9:.0f} GB")
    except Exception: pass
    v.after(3000, medir)

def cerrar():
    try: open(GEOM, "w").write(v.geometry())
    except Exception: pass
    v.destroy()
v.protocol("WM_DELETE_WINDOW", cerrar)

def correr():
    try: J.main()
    except Exception as e: lineas.put(f"(Error: {str(e)[:120]})")
    lineas.put("(Jarvis se apagó. Cierra la ventana o vuelve a abrirlo.)"); estados.put("mudo")
threading.Thread(target=correr, daemon=True).start()
refrescar(); animar(); medir(); v.mainloop()
