import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

fig, ax = plt.subplots(figsize=(13, 7.5), dpi=180)
ax.set_xlim(0, 14)
ax.set_ylim(0, 9)
ax.axis("off")

def draw_box(x, y, w, h, text, bg="#1e293b", edge="#38bdf8", fg="#f8fafc", fontsize=9.5, bold=False):
    box = FancyBboxPatch(
        (x - w / 2, y - h / 2), w, h,
        boxstyle="round,pad=0.12,rounding_size=0.18",
        linewidth=1.5, edgecolor=edge, facecolor=bg
    )
    ax.add_patch(box)
    ax.text(
        x, y, text, color=fg, fontsize=fontsize,
        fontweight="bold" if bold else "normal",
        ha="center", va="center", linespacing=1.35
    )

def connect(x1, y1, x2, y2, color="#64748b"):
    mid_x = (x1 + x2) / 2
    ax.plot([x1, mid_x, x2], [y1, y1, y2], color=color, linewidth=1.6, alpha=0.85)
    ax.scatter([x2], [y2], color=color, s=22, zorder=4)

# Wurzelknoten (links)
root = (2.1, 4.5)
draw_box(
    root[0], root[1], 3.2, 1.5,
    "Ausgangspunkt\nMenschheitsdaten, Skalierung\n& rekursive Schleifen",
    bg="#0f172a", edge="#38bdf8", fontsize=10, bold=True
)

# Hauptäste (Mitte)
branches = [
    ("Struktur & Takt", "Hoher Takt, Parallelität\n& Musterabgleich", 6.8, 7.2, "#38bdf8"),
    ("Dynamik & Anstoß", "Eigenschleifen, Interaktion\n& neue Lösungswege", 6.8, 4.5, "#a78bfa"),
    ("Zurechnung & Folgen", "Verantwortung der Erbauer\n& keine Ausreden", 6.8, 1.8, "#f59e0b"),
]

# Endknoten (rechts, divergent)
leaves = [
    (6.8, 7.2, 11.7, 8.1, "Gleiches Grundprinzip wie\nevolutionäre Verdichtung", "#38bdf8"),
    (6.8, 7.2, 11.7, 6.4, "Vorteil bei Tempo &\nDatenmenge", "#38bdf8"),
    (6.8, 4.5, 11.7, 4.9, "Potenzial latent oder\naktiv wirksam", "#a78bfa"),
    (6.8, 4.5, 11.7, 3.6, "Re-Kombination früherer\nProblemlagen", "#a78bfa"),
    (6.8, 1.8, 11.7, 2.2, "Direkte Rechenschaft\nfür Architektur & Freigabe", "#f59e0b"),
    (6.8, 1.8, 11.7, 0.9, "„Unvorhersehbar“ als\nVerantwortungsflucht", "#f59e0b"),
]

for title, desc, bx, by, col in branches:
    connect(root[0] + 1.6, root[1], bx - 1.45, by, color=col)
    draw_box(bx, by, 2.9, 1.15, f"{title}\n{desc}", bg="#1e293b", edge=col, fontsize=8.8, bold=True)

for x1, y1, x2, y2, label, col in leaves:
    connect(x1 + 1.45, y1, x2 - 1.65, y2, color=col)
    draw_box(x2, y2, 3.3, 0.9, label, bg="#111827", edge=col, fontsize=8.5)

plt.title("Divergentes Schaubild: Skalierung, Dynamik & Zurechnung", color="#0f172a", fontsize=13, fontweight="bold", pad=14)
plt.tight_layout()
plt.savefig("divergentes_schaubild.png", dpi=180, bbox_inches="tight")
print("Gespeichert unter: divergentes_schaubild.png")
