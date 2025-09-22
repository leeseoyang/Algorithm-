import sys, random, time
from math import hypot
from typing import List, Tuple

from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QPushButton,
    QHBoxLayout, QVBoxLayout, QGraphicsView, QGraphicsScene, QMessageBox
)
from PyQt5.QtGui import QPen, QBrush, QPainter
from PyQt5.QtCore import Qt

Point = Tuple[float, float]
Pair  = Tuple[Point, Point]

def closest_pair_bruteforce(pts: List[Point]):
    n = len(pts)
    best_d = float("inf")
    best_pair = (pts[0], pts[1])
    for i in range(n - 1):
        x1, y1 = pts[i]
        for j in range(i + 1, n):
            x2, y2 = pts[j]
            d = hypot(x1 - x2, y1 - y2)
            if d < best_d:
                best_d = d
                best_pair = (pts[i], pts[j])
    return best_d, best_pair

def closest_pair(points: List[Point]):
    Px = sorted(points)
    Py = sorted(points, key=lambda p: p[1])

    def solve(Px: List[Point], Py: List[Point]):
        n = len(Px)
        if n <= 3:
            return closest_pair_bruteforce(Px)

        mid = n // 2
        midx = Px[mid][0]
        Lx, Rx = Px[:mid], Px[mid:]

        Ly, Ry = [], []
        for p in Py:
            (Ly if p[0] < midx else Ry).append(p)

        dl, pair_l = solve(Lx, Ly)
        dr, pair_r = solve(Rx, Ry)
        d, best_pair = (dl, pair_l) if dl < dr else (dr, pair_r)

        strip = [p for p in Py if abs(p[0] - midx) < d]
        m = len(strip)
        for i in range(m):
            for j in range(i + 1, min(i + 7, m)):
                p, q = strip[i], strip[j]
                dist = hypot(p[0] - q[0], p[1] - q[1])
                if dist < d:
                    d, best_pair = dist, (p, q)
        return d, best_pair

    return solve(Px, Py)

class Main(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Closest Pair - Demo")
        self.canvas_w, self.canvas_h = 1080, 620
        self.n_points = 500
        self.points: List[Point] = []
        self.line_item = None

        view = QGraphicsView()
        view.setRenderHint(QPainter.Antialiasing)
        self.scene = QGraphicsScene(0, 0, self.canvas_w, self.canvas_h)
        self.scene.setBackgroundBrush(QBrush(Qt.lightGray).color().lighter(130))
        view.setScene(self.scene)

        btn_gen = QPushButton("생성")
        btn_bf  = QPushButton("Bute Force")
        btn_dc  = QPushButton("Divide & Conquer")

        btn_gen.clicked.connect(self.gen_points)
        btn_bf.clicked.connect(lambda: self.run_and_show(closest_pair_bruteforce, "BF"))
        btn_dc.clicked.connect(lambda: self.run_and_show(closest_pair, "DC"))

        btn_row = QHBoxLayout()
        btn_row.addStretch(1)
        btn_row.addWidget(btn_gen)
        btn_row.addWidget(btn_bf)
        btn_row.addWidget(btn_dc)
        btn_row.addStretch(1)

        root = QVBoxLayout()
        root.addWidget(view)
        root.addLayout(btn_row)

        container = QWidget()
        container.setLayout(root)
        self.setCentralWidget(container)

        self.gen_points()

    def gen_points(self):
        self.scene.clear()
        self.line_item = None
        margin = 20
        self.points = [
            (random.randint(margin, self.canvas_w - margin),
             random.randint(margin, self.canvas_h - margin))
            for _ in range(self.n_points)
        ]
        pen = QPen(Qt.black); pen.setWidth(0)
        brush = QBrush(Qt.black)
        for x, y in self.points:
            self.scene.addRect(x - 1, y - 1, 2, 2, pen, brush)

    def draw_pair(self, p: Point, q: Point):
        if self.line_item:
            self.scene.removeItem(self.line_item)
        pen = QPen(Qt.red); pen.setWidth(3)
        self.line_item = self.scene.addLine(p[0], p[1], q[0], q[1], pen)

    def run_and_show(self, fn, tag: str):
        if len(self.points) < 2:
            return
        t0 = time.perf_counter()
        d, pair = fn(self.points)
        ms = (time.perf_counter() - t0) * 1000.0
        self.draw_pair(*pair)
        msg = f"{pair[0]}-{pair[1]} : {d}\n{tag} 실행시간: {ms:.3f} ms\nN={len(self.points)}"
        QMessageBox.information(self, "결과", msg)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = Main()
    w.resize(1200, 720)
    w.show()
    sys.exit(app.exec_())
