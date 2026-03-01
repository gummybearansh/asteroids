# Asteroids Clone

A high-performance clone of the classic arcade shooter _Asteroids_, built using **Python** and **Pygame**.

This project features smooth physics-based movement (inertia & speed limiting), asteroid splitting mechanics, and screen wrapping.

## 🚀 Features

- **Asteroid Splitting:** Large asteroids break into smaller chunks when destroyed, conserving momentum.
- **Physics-Based Movement:** Implements velocity capping and friction for responsive spaceship control.
- **Screen Wrapping:** Entities seamlessly warp across screen edges.
- **Optimized Rendering:** Smooth 60 FPS gameplay.

## 🛠️ Tech Stack

- **Language:** Python 3.12+
- **Library:** Pygame
- **Package Manager:** [uv](https://github.com/astral-sh/uv) (for ultra-fast dependency management)

## 📦 Installation & Setup

This project uses **uv** for dependency management.

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/asteroid-game.git
cd asteroid-game
```

### 2. Initialize the virtual environment

Create a virtual environment using `uv`.

```bash
uv venv
```

### 3. Activate the environment

- **MacOS / Linux:**

  ```bash
  source .venv/bin/activate
  ```

- **Windows:**
  ```powershell
  .venv\Scripts\activate
  ```

### 4. Install dependencies

Install Pygame directly into the environment.

```bash
uv pip install pygame
```

_(Optional: If you have a `pyproject.toml` or `requirements.txt`, you can run `uv sync` or `uv pip install -r requirements.txt` instead)_

## 🎮 How to Run

Once the environment is active, you can launch the game directly:

```bash
uv run main.py
```

## 🕹️ Controls

| Key                 | Action                |
| :------------------ | :-------------------- |
| **W / Up Arrow**    | Thrust / Move Forward |
| **A / Left Arrow**  | Rotate Left           |
| **D / Right Arrow** | Rotate Right          |
| **Spacebar**        | Shoot                 |
| **Esc**             | Pause / Quit          |

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License.
