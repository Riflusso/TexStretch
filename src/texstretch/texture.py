from pathlib import Path

import numpy as np
from OpenGL import GL
from PIL import Image, ImageDraw


def _generate_fallback_image(size: int = 256) -> Image.Image:
    """Генерирует тестовую текстуру в палитре Catppuccin Mocha, если файл не найден."""
    img = Image.new("RGBA", (size, size), (49, 50, 68, 255))  # Surface0
    draw = ImageDraw.Draw(img)

    tile = size // 8
    for row in range(8):
        for col in range(8):
            if (row + col) % 2 == 0:
                x0, y0 = col * tile, row * tile
                draw.rectangle([x0, y0, x0 + tile - 1, y0 + tile - 1], fill=(137, 180, 250, 255))  # Blue

    # Контрастная рамка по краям текстуры, чтобы было чётко видно границы при растяжении
    draw.rectangle([0, 0, size - 1, size - 1], outline=(203, 166, 247, 255), width=6)  # Mauve
    return img


def load_texture(image_path: str = "assets/texture.png") -> tuple[int, int, int]:
    """Загружает текстуру с диска или создаёт процедурную. Возвращает (tex_id, width, height)."""
    path = Path(image_path)
    if path.exists():
        img = Image.open(path).convert("RGBA")
    else:
        img = _generate_fallback_image(256)

    width, height = img.size
    pixels = np.array(img, dtype=np.uint8)

    tex_id = GL.glGenTextures(1)
    GL.glBindTexture(GL.GL_TEXTURE_2D, tex_id)
    GL.glTexParameteri(GL.GL_TEXTURE_2D, GL.GL_TEXTURE_MIN_FILTER, GL.GL_LINEAR)
    GL.glTexParameteri(GL.GL_TEXTURE_2D, GL.GL_TEXTURE_MAG_FILTER, GL.GL_LINEAR)
    GL.glTexParameteri(GL.GL_TEXTURE_2D, GL.GL_TEXTURE_WRAP_S, GL.GL_CLAMP_TO_EDGE)
    GL.glTexParameteri(GL.GL_TEXTURE_2D, GL.GL_TEXTURE_WRAP_T, GL.GL_CLAMP_TO_EDGE)

    GL.glTexImage2D(
        GL.GL_TEXTURE_2D, 0, GL.GL_RGBA, width, height, 0, GL.GL_RGBA, GL.GL_UNSIGNED_BYTE, pixels
    )
    return tex_id, width, height


def draw_texture(tex_id: int, x: float, y: float, width: float, height: float) -> None:
    """Рисует текстуру в прямоугольнике от (x, y) размером (width, height)."""
    GL.glEnable(GL.GL_TEXTURE_2D)
    GL.glBindTexture(GL.GL_TEXTURE_2D, tex_id)
    GL.glColor3f(1.0, 1.0, 1.0)

    GL.glBegin(GL.GL_QUADS)
    GL.glTexCoord2f(0.0, 0.0); GL.glVertex2f(x, y)
    GL.glTexCoord2f(1.0, 0.0); GL.glVertex2f(x + width, y)
    GL.glTexCoord2f(1.0, 1.0); GL.glVertex2f(x + width, y + height)
    GL.glTexCoord2f(0.0, 1.0); GL.glVertex2f(x, y + height)
    GL.glEnd()

    GL.glDisable(GL.GL_TEXTURE_2D)


def delete_texture(tex_id: int) -> None:
    if tex_id:
        GL.glDeleteTextures([tex_id])
