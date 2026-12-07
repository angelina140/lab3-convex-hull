"""
Лабораторна робота: Опукла оболонка множини точок.

Програма:
  1) зчитує датасет (пари цілих чисел x y) з файлу;
  2) знаходить опуклу оболонку алгоритмом Ендрю (monotone chain), O(n log n);
  3) зберігає оболонку окремим датасетом (вершини в порядку обходу проти год. стрілки);
  4) створює полотно 960x540 пкс;
  5) малює точки вихідного датасету та опуклу оболонку відрізками синього кольору;
  6) зберігає результат у графічний файл (PNG).

Запуск:  python3 convex_hull.py DS7.txt Готово
"""
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

CANVAS_W, CANVAS_H = 960, 540   # розмір полотна, пкс
DPI = 100                        # 9.6 x 5.4 дюйма * 100 dpi = 960 x 540 пкс


def read_points(path):
    """Зчитує пари цілих чисел (x, y) з текстового файлу."""
    points = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            parts = line.split()
            if len(parts) < 2:
                continue
            points.append((int(parts[0]), int(parts[1])))
    return points


def cross(o, a, b):
    """Векторний добуток (OA x OB). > 0 — лівий поворот, < 0 — правий, 0 — колінеарні."""
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def convex_hull(points):
    """Алгоритм Ендрю (monotone chain). Повертає вершини оболонки
    без повторення першої точки; колінеарні точки на ребрах відкидаються."""
    pts = sorted(set(points))
    if len(pts) <= 2:
        return pts

    lower = []
    for p in pts:                      # нижня частина оболонки (зліва направо)
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)

    upper = []
    for p in reversed(pts):            # верхня частина оболонки (справа наліво)
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)

    # останні точки кожної частини збігаються з першими точками іншої
    return lower[:-1] + upper[:-1]


def save_points(points, path):
    with open(path, "w", encoding="utf-8") as f:
        for x, y in points:
            f.write(f"{x} {y}\n")


def draw(points, hull, path):
    fig = plt.figure(figsize=(CANVAS_W / DPI, CANVAS_H / DPI), dpi=DPI)
    ax = fig.add_axes([0, 0, 1, 1])          # вісь займає все полотно
    ax.set_xlim(0, CANVAS_W)
    ax.set_ylim(0, CANVAS_H)                 # декартові координати: (0,0) — лівий нижній кут, Y вгору
    ax.set_aspect("equal")
    ax.axis("off")
    fig.patch.set_facecolor("white")

    # точки вихідного датасету
    xs, ys = zip(*points)
    ax.scatter(xs, ys, s=1, c="black", marker="s", linewidths=0)

    # опукла оболонка — відрізки синього кольору (замикаємо контур)
    closed = hull + [hull[0]]
    hx, hy = zip(*closed)
    ax.plot(hx, hy, color="blue", linewidth=1.5)

    fig.savefig(path, dpi=DPI)
    plt.close(fig)


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else "DS7.txt"
    out_dir = sys.argv[2] if len(sys.argv) > 2 else "."
    os.makedirs(out_dir, exist_ok=True)

    points = read_points(src)
    hull = convex_hull(points)

    name = os.path.splitext(os.path.basename(src))[0]
    hull_path = os.path.join(out_dir, f"{name}_hull.txt")
    img_path = os.path.join(out_dir, f"{name}_hull.png")

    save_points(hull, hull_path)
    draw(points, hull, img_path)

    print(f"Точок у датасеті: {len(points)}")
    print(f"Вершин опуклої оболонки: {len(hull)}")
    print(f"Оболонка збережена: {hull_path}")
    print(f"Зображення збережене: {img_path}")


if __name__ == "__main__":
    main()
