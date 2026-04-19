
import tkinter as tk
from tkinter import messagebox

BG_COLOR = "#ffe4ec"
BTN_COLOR = "#ffb6c1"
HOVER_COLOR = "#ff99aa"
TEXT_COLOR = "#ffffff"

class TicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic-Tac-Toe💖")
        self.root.configure(bg=BG_COLOR)

        self.current_player = "X"
        self.buttons = [[None for _ in range(3)] for _ in range(3)]

        self.create_board()

    def create_board(self):
        for i in range(3):
            for j in range(3):
                btn = tk.Button(self.root, text="", font=("Arial", 24, "bold"), width=5, height=2,
                                bg=BTN_COLOR, fg=TEXT_COLOR, activebackground=HOVER_COLOR,
                                command=lambda i=i, j=j: self.on_click(i, j))
                btn.grid(row=i, column=j, padx=5, pady=5)
                self.buttons[i][j] = btn

    def on_click(self, i, j):
        if self.buttons[i][j]["text"] == "":
            self.buttons[i][j]["text"] = self.current_player

            if self.check_winner():
                messagebox.showinfo("Game over ", f"player {self.current_player} won!")
                self.reset_board()
            elif self.is_draw():
                messagebox.showinfo("tie", "Draw! ")
                self.reset_board()
            else:
                self.current_player = "O" if self.current_player == "X" else "X"

    def check_winner(self):
        for i in range(3):
            if self.buttons[i][0]["text"] == self.buttons[i][1]["text"] == self.buttons[i][2]["text"] != "":
                return True
            if self.buttons[0][i]["text"] == self.buttons[1][i]["text"] == self.buttons[2][i]["text"] != "":
                return True

        if self.buttons[0][0]["text"] == self.buttons[1][1]["text"] == self.buttons[2][2]["text"] != "":
            return True
        if self.buttons[0][2]["text"] == self.buttons[1][1]["text"] == self.buttons[2][0]["text"] != "":
            return True

        return False

    def is_draw(self):
        for row in self.buttons:
            for btn in row:
                if btn["text"] == "":
                    return False
        return True

    def reset_board(self):
        for row in self.buttons:
            for btn in row:
                btn["text"] = ""
        self.current_player = "X"


if __name__ == "__main__":
    root = tk.Tk()
    game = TicTacToe(root)
    root.mainloop()


# =========================
# 🌐 HTML (estrutura)
# =========================

html_code = """
<!DOCTYPE html>
<html>
<head>
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <div class="grid" id="grid"></div>

<script>
let currentPlayer = 'X';
const grid = document.getElementById('grid');

for (let i = 0; i < 9; i++) {
  const cell = document.createElement('div');
  cell.classList.add('cell');
  cell.addEventListener('click', () => {
    if (cell.textContent === '') {
      cell.textContent = currentPlayer;
      currentPlayer = currentPlayer === 'X' ? 'O' : 'X';
    }
  });
  grid.appendChild(cell);
}
</script>
</body>
</html>
"""


# =========================
# 🎨 CSS (arquivo style.css)
# =========================

css_code = """
body {
  background-color: #ffe4ec;
  display: flex;
  justify-content: center;
  align-items: center;
  height: 100vh;
  font-family: Arial;
}

.grid {
  display: grid;
  grid-template-columns: repeat(3, 100px);
  gap: 12px;
}

.cell {
  width: 100px;
  height: 100px;
  background-color: #ffb6c1;
  display: flex;
  justify-content: center;
  align-items: center;
  font-size: 2em;
  color: white;
  cursor: pointer;
  border-radius: 20px;
  box-shadow: 0 6px #ff8fa3;
  transition: 0.2s;
}

.cell:hover {
  background-color: #ff99aa;
  transform: translateY(3px);
}
"""


