import ctypes

import sdl3


def handle_events(
    current_w: float,
    current_h: float,
    base_w: float,
    base_h: float,
    is_mouse_down: bool,
    dpi_scale_x: float,
    dpi_scale_y: float,
) -> tuple[bool, float, float, bool]:
    event = sdl3.SDL_Event()

    while sdl3.SDL_PollEvent(ctypes.byref(event)):
        if event.type == sdl3.SDL_EVENT_QUIT:
            return False, current_w, current_h, is_mouse_down

        elif event.type == sdl3.SDL_EVENT_KEY_DOWN:
            scancode = event.key.scancode
            if scancode == sdl3.SDL_SCANCODE_ESCAPE:
                return False, current_w, current_h, is_mouse_down
            if scancode == sdl3.SDL_SCANCODE_R:
                current_w = base_w
                current_h = base_h

        elif event.type == sdl3.SDL_EVENT_MOUSE_BUTTON_DOWN:
            if event.button.button == sdl3.SDL_BUTTON_LEFT:
                is_mouse_down = True
                current_w = max(1.0, event.button.x * dpi_scale_x)
                current_h = max(1.0, event.button.y * dpi_scale_y)

        elif event.type == sdl3.SDL_EVENT_MOUSE_BUTTON_UP:
            if event.button.button == sdl3.SDL_BUTTON_LEFT:
                is_mouse_down = False

        elif event.type == sdl3.SDL_EVENT_MOUSE_MOTION and is_mouse_down:
            current_w = max(1.0, event.motion.x * dpi_scale_x)
            current_h = max(1.0, event.motion.y * dpi_scale_y)

    return True, current_w, current_h, is_mouse_down
