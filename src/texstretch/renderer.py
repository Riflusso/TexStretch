from OpenGL import GL

from .styles import BG_COLOR
from .texture import draw_texture
from .ui import draw_label


def setup_ortho(width: int, height: int) -> None:
    GL.glViewport(0, 0, width, height)
    GL.glMatrixMode(GL.GL_PROJECTION)
    GL.glLoadIdentity()
    GL.glOrtho(0, width, height, 0, -1, 1)
    GL.glMatrixMode(GL.GL_MODELVIEW)
    GL.glLoadIdentity()


def render_scene(width: int, height: int, tex_id: int, tex_w: float, tex_h: float) -> None:
    setup_ortho(width, height)

    GL.glClearColor(*BG_COLOR, 1.0)
    GL.glClear(GL.GL_COLOR_BUFFER_BIT)

    draw_texture(tex_id, 0.0, 0.0, tex_w, tex_h)

    draw_label(
        f"[ЛКМ] Растянуть к курсору  |  Размер: {int(tex_w)}x{int(tex_h)} px  |  [R] Сброс  |  [Esc] Выход",
        16.0,
        float(height) - 34.0,
    )
