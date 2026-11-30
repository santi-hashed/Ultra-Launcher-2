import os
from PIL import Image, ImageDraw


def asegurar_logo():
  if os.path.exists("ultra_logo.png"):
    return "ultra_logo.png"
  img = Image.new("RGBA", (128, 128), (0, 0, 0, 0))
  draw = ImageDraw.Draw(img)
  # Escudo exterior azul oscuro y borde verde claro neón
  draw.rounded_rectangle((8, 8, 120, 120), radius=28, fill="#1e3a8a", outline="#4ade80", width=5)
  # Núcleo interior gris medio negro
  draw.polygon([(64, 22), (104, 64), (64, 106), (24, 64)], fill="#121217", outline="#38bdf8")
  # Rayo / "U" central blanco perla y verde claro
  draw.polygon([(58, 34), (78, 34), (66, 60), (82, 60), (52, 96), (62, 66), (46, 66)], fill="#4ade80")
  img.save("ultra_logo.png")
  return "ultra_logo.png"


if __name__ == "__main__":
  asegurar_logo()
