import ctypes

import sdl3
from OpenGL import GL

from .texture import delete_texture, draw_texture, load_texture

# Фон Catppuccin Mocha: Base (#1e1e2e)
BG_COLOR = (30 / 255, 30 / 255, 46 / 255)


def init_window(title: bytes, width: int, height: int):
    if not sdl3.SDL_Init(sdl3.SDL_INIT_VIDEO):
        raise RuntimeError(f"SDL_Init failed: {sdl3.SDL_GetError().decode()}")

    sdl3.SDL_GL_SetAttribute(sdl3.SDL_GL_CONTEXT_MAJOR_VERSION, 2)
    sdl3.SDL_GL_SetAttribute(sdl3.SDL_GL_CONTEXT_MINOR_VERSION, 1)
    sdl3.SDL_GL_SetAttribute(sdl3.SDL_GL_DOUBLEBUFFER, 1)

    window = sdl3.SDL_CreateWindow(
        title,
        width,
        height,
        sdl3.SDL_WINDOW_OPENGL | sdl3.SDL_WINDOW_RESIZABLE,
    )
    if not window:
        sdl3.SDL_Quit()
        raise RuntimeError(f"SDL_CreateWindow failed: {sdl3.SDL_GetError().decode()}")

    gl_context = sdl3.SDL_GL_CreateContext(window)
    if not gl_context:
        sdl3.SDL_DestroyWindow(window)
        sdl3.SDL_Quit()
        raise RuntimeError(f"SDL_GL_CreateContext failed: {sdl3.SDL_GetError().decode()}")

    sdl3.SDL_GL_MakeCurrent(window, gl_context)
    sdl3.SDL_GL_SetSwapInterval(1)

    GL.glEnable(GL.GL_BLEND)
    GL.glBlendFunc(GL.GL_SRC_ALPHA, GL.GL_ONE_MINUS_SRC_ALPHA)

    return window, gl_context


def setup_ortho(width: int, height: int) -> None:
    """Настраивает 2D-проекцию: (0, 0) в левом верхнем углу, ось Y вниз."""
    GL.glViewport(0, 0, width, height)
    GL.glMatrixMode(GL.GL_PROJECTION)
    GL.glLoadIdentity()
    GL.glOrtho(0, width, height, 0, -1, 1)
    GL.glMatrixMode(GL.GL_MODELVIEW)
    GL.glLoadIdentity()


def handle_events() -> bool:
    event = sdl3.SDL_Event()
    while sdl3.SDL_PollEvent(ctypes.byref(event)):
        if event.type == sdl3.SDL_EVENT_QUIT:
            return False

        if event.type == sdl3.SDL_EVENT_KEY_DOWN:
            if event.key.scancode == sdl3.SDL_SCANCODE_ESCAPE:
                return False

    return True


def render(width: int, height: int, tex_id: int, tex_w: float, tex_h: float) -> None:
    setup_ortho(width, height)

    GL.glClearColor(*BG_COLOR, 1.0)
    GL.glClear(GL.GL_COLOR_BUFFER_BIT)

    # Текстура помещена строго в верхний левый угол (0, 0)
    draw_texture(tex_id, 0.0, 0.0, tex_w, tex_h)


def cleanup(window, gl_context, tex_id: int) -> None:
    delete_texture(tex_id)
    sdl3.SDL_GL_DestroyContext(gl_context)
    sdl3.SDL_DestroyWindow(window)
    sdl3.SDL_Quit()


def main() -> None:
    width, height = 900, 600
    window, gl_context = init_window(b"TexStretch - OpenGL", width, height)

    tex_id, base_w, base_h = load_texture("assets/texture.png")
    current_w = float(base_w)
    current_h = float(base_h)

    w_ptr = ctypes.c_int(width)
    h_ptr = ctypes.c_int(height)

    running = True
    while running:
        running = handle_events()

        sdl3.SDL_GetWindowSizeInPixels(window, ctypes.byref(w_ptr), ctypes.byref(h_ptr))
        render(w_ptr.value, h_ptr.value, tex_id, current_w, current_h)

        sdl3.SDL_GL_SwapWindow(window)

    cleanup(window, gl_context, tex_id)


if __name__ == "__main__":
    main()
