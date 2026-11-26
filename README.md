# TexStretch — Interactive Texture Stretching (OpenGL)

**English** | [Русский](README.ru.md)

An interactive 2D OpenGL application built with Python and PySDL3 that places a texture in the top-left corner and stretches it to the mouse cursor position on click and drag.

## Demo

![Demo](assets/demo.gif)

## Task Description

Develop a program in which a texture is placed in the top-left corner of the window, and when a mouse button is pressed, the texture stretches to the position of the mouse cursor.

## Tech Stack

- **Language:** Python
- **Graphics & Windowing:** PyOpenGL, PySDL3
- **Image Processing & Arrays:** Pillow, NumPy
- **Package Manager:** `uv`

## Features & Controls

- **Click & Drag Stretching:** Stretches the texture from `(0, 0)` directly to the cursor coordinates on left mouse button press or drag.
- **Custom or Procedural Texture:** Loads `assets/texture.png` if present, or automatically generates a Catppuccin Mocha checkerboard texture out of the box.
- **HiDPI Aware:** Properly maps logical mouse coordinates to physical OpenGL framebuffer pixels.

| Key / Action              | Description                          |
| :------------------------ | :----------------------------------- |
| `Left Mouse Click / Drag` | Stretch texture to cursor position   |
| `R`                       | Reset texture to original dimensions |
| `Esc`                     | Quit application                     |

## Build & Run

1. Clone the repository:

```bash
git clone https://github.com/Riflusso/TexStretch.git
cd TexStretch
```

2. Sync dependencies and run with `uv`:

```bash
uv run texstretch
```
