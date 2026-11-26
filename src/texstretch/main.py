import ctypes

import sdl3

from .input import handle_events
from .renderer import render_scene
from .texture import load_texture
from .window import cleanup, init_window


def main() -> None:
    width, height = 900, 600
    window, gl_context = init_window(b"TexStretch", width, height)

    tex_id, base_w, base_h = load_texture("assets/texture.png")
    current_w = float(base_w)
    current_h = float(base_h)
    is_mouse_down = False

    win_w, win_h = ctypes.c_int(width), ctypes.c_int(height)
    pix_w, pix_h = ctypes.c_int(width), ctypes.c_int(height)

    running = True
    while running:
        sdl3.SDL_GetWindowSize(window, ctypes.byref(win_w), ctypes.byref(win_h))
        sdl3.SDL_GetWindowSizeInPixels(window, ctypes.byref(pix_w), ctypes.byref(pix_h))

        dpi_scale_x = pix_w.value / max(1, win_w.value)
        dpi_scale_y = pix_h.value / max(1, win_h.value)

        running, current_w, current_h, is_mouse_down = handle_events(
            current_w, current_h, float(base_w), float(base_h), is_mouse_down, dpi_scale_x, dpi_scale_y
        )

        render_scene(pix_w.value, pix_h.value, tex_id, current_w, current_h)
        sdl3.SDL_GL_SwapWindow(window)

    cleanup(window, gl_context, tex_id)


if __name__ == "__main__":
    main()
