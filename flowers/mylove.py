"""Saves a bouquet of flowers as bouquet.svg (no screen needed)."""

# (x, y, petal color, size)
FLOWERS = [
    (170, 210, "#e63971", 40), (230, 140, "#ffb703", 42),
    (310, 110, "#d62828", 46), (390, 145, "#9d4edd", 42),
    (440, 220, "#ff7b54", 40), (240, 230, "#ff8fab", 44),
    (350, 220, "#f72585", 44), (295, 185, "#ffffff", 38),
]


def flower(x, y, color, size):
    petals = "".join(
        f'<ellipse cx="{x}" cy="{y - size / 2}" rx="{size / 3}" ry="{size / 1.8}" '
        f'fill="{color}" stroke="#7a1f3d" transform="rotate({a} {x} {y})"/>'
        for a in range(0, 360, 45)
    )
    return petals + f'<circle cx="{x}" cy="{y}" r="{size / 3}" fill="#ffd60a"/>'


parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 650">',
         '<rect width="600" height="650" fill="#fdf0f3"/>']

# stems
for x, y, _, _ in FLOWERS:
    parts.append(f'<path d="M300 430 L{x} {y}" stroke="#2d6a4f" stroke-width="7"/>')
    parts.append(f'<path d="M300 430 L{300 - (x - 300) * 0.3} 560" stroke="#2d6a4f" stroke-width="7"/>')

# leaves
for angle in (-70, -45, 45, 70):
    parts.append(f'<ellipse cx="300" cy="260" rx="28" ry="80" fill="#52b788" '
                 f'transform="rotate({angle} 300 420)"/>')

parts += [flower(*f) for f in FLOWERS]

# paper wrap and ribbon
parts.append('<path d="M185 310 L300 530 L300 390 Z" fill="#e9c9a0"/>')
parts.append('<path d="M415 310 L300 530 L300 390 Z" fill="#ddb892"/>')
parts.append('<path d="M300 430 L245 405 L245 455 Z M300 430 L355 405 L355 455 Z '
             'M300 430 L265 500 L290 495 Z M300 430 L335 500 L310 495 Z" fill="#c1121f"/>')
parts.append('<circle cx="300" cy="430" r="12" fill="#780000"/></svg>')

with open("bouquet.svg", "w") as file:
    file.write("\n".join(parts))

print("Saved bouquet.svg")