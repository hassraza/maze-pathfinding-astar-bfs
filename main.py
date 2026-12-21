"""Spyder: press F5, click squares to edit, then click Find path."""
from collections import deque
from heapq import heappop, heappush
from math import hypot
from PyQt6.QtWidgets import (QApplication, QWidget, QLabel, QVBoxLayout,
                             QHBoxLayout, QGridLayout, QPushButton, QComboBox)


class obstacle_avoiding_agent:
    def __init__(self):
        self.generate_2d_grid(10, 10)

    def generate_2d_grid(self, length, width):
        self.length, self.width = length, width
        self.grid = [[1] * width for _ in range(length)]

    def free(self, x, y):
        return (0 <= x < self.length and 0 <= y < self.width
                and self.grid[x][y] == 1)

    def _get_neighbours(self, x, y):
        return [p for p in ((x,y-1), (x-1,y), (x,y+1), (x+1,y))
                if self.free(*p)]

    def bfs(self, start, goal):
        return self.search(start, goal, "BFS")

    def a_star(self, st_x, st_y, destination, mode="Manhattan"):
        return self.search((st_x, st_y), tuple(destination), mode)

    def search(self, start, goal, mode):
        if not self.free(*start) or not self.free(*goal):
            return None
        self.expanded = 0
        parent = {start: None}
        cost = {start: 0}
        # BFS uses a FIFO queue. A* ranks all pending cells by f = g + h.
        fifo = mode == "BFS"
        pending = deque([start]) if fifo else [(0, 0, start)]
        while pending:
            if fifo:
                cell = pending.popleft()
            else:
                f, g, cell = heappop(pending)
                if g != cost[cell]:
                    continue
            self.expanded += 1
            if cell == goal:
                path = []
                while cell is not None:
                    path.append(cell)
                    cell = parent[cell]
                return path[::-1], self.expanded

            for p in self._get_neighbours(*cell):
                g = cost[cell] + 1
                if g >= cost.get(p, float("inf")):
                    continue
                parent[p] = cell
                cost[p] = g
                if fifo:
                    pending.append(p)
                else:
                    dx, dy = abs(p[0]-goal[0]), abs(p[1]-goal[1])
                    h = hypot(dx, dy) if mode == "Euclidean" else dx + dy
                    heappush(pending, (g+h, g, p))
        return None


class Window(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("A* and BFS | Obstacle avoidance")
        self.setStyleSheet("""
            QWidget {background:#f2f5fa; color:#18304a; font-size:14px}
            QPushButton,QComboBox {background:white; padding:7px; border-radius:5px}
            QPushButton:hover {background:#dce8ff}
        """)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20,20,20,20)
        layout.addWidget(QLabel("<h2>Find the shortest path</h2>"))
        layout.addWidget(QLabel("Choose a tool and click a square. Click a wall again to erase it."))
        controls = QHBoxLayout()
        layout.addLayout(controls)
        self.tool = QComboBox()
        self.tool.addItems(["Wall / erase", "Move start", "Move goal"])
        self.mode = QComboBox()
        self.mode.addItems(["A* Manhattan", "A* Euclidean", "BFS"])
        self.run = QPushButton("Find path")
        self.run.setStyleSheet("background:#2359c4;color:white;font-weight:bold")
        reset = QPushButton("Reset")
        for widget in (self.tool, self.mode, self.run, reset):
            controls.addWidget(widget)
        board = QGridLayout()
        board.setSpacing(3)
        layout.addLayout(board)
        self.cells = {}
        for x in range(10):
            for y in range(10):
                button = QPushButton()
                button.setFixedSize(40, 40)
                button.setToolTip(f"Row {x+1}, column {y+1}")
                button.clicked.connect(lambda checked, p=(x,y): self.edit(p))
                board.addWidget(button, x, y)
                self.cells[x,y] = button
        self.status = QLabel()
        layout.addWidget(self.status)
        self.run.clicked.connect(self.solve)
        reset.clicked.connect(self.reset)
        self.mode.currentIndexChanged.connect(lambda _: self.draw())
        self.reset()

    def reset(self):
        self.agent = obstacle_avoiding_agent()
        self.start, self.goal = (0,0), (9,9)
        self.tool.setCurrentIndex(0)
        self.draw()

    def edit(self, p):
        if p in (self.start, self.goal):
            return
        x, y = p
        tool = self.tool.currentIndex()
        if tool == 0:
            self.agent.grid[x][y] ^= 1
        else:
            self.agent.grid[x][y] = 1
            if tool == 1:
                self.start = p
            else:
                self.goal = p
        self.draw()

    def solve(self):
        mode = self.mode.currentText().split()[-1]
        if mode == "BFS":
            result = self.agent.bfs(self.start, self.goal)
        else:
            result = self.agent.a_star(*self.start, self.goal, mode)
        if result is None:
            self.draw((), "No path found. Remove a wall and try again.")
            return
        path, count = result
        self.draw(path, f"Cost: {len(path)-1} steps    |    Nodes expanded: {count}")
        print(self.mode.currentText(), "path (row, column):", [(x+1,y+1) for x,y in path])

    def draw(self, path=(), message="S = start     G = goal     Dark = wall     Blue = route"):
        self.status.setText(message)
        for p, button in self.cells.items():
            color = "white" if self.agent.free(*p) else "#26394e"
            label = ""
            if p == self.start:
                color, label = "#087a62", "S"
            elif p == self.goal:
                color, label = "#c43850", "G"
            elif p in path:
                color, label = "#3471df", "•"
            button.setText(label)
            button.setStyleSheet("QPushButton {background:"+color+
                                 ";color:white;font-weight:bold;border-radius:5px}"
                                 "QPushButton:hover {border:2px solid #efaa24}")


if __name__ == "__main__":
    app = QApplication.instance() or QApplication([])
    window = Window()
    window.show()
    app.exec()
