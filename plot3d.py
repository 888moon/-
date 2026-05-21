"""
3D Function Plotter
-------------------
Plots a 3D surface and contour for a user-supplied 2-variable function z = f(x, y).

Usage:
    python plot3d.py "<expr>" [--xmin N] [--xmax N] [--ymin N] [--ymax N] [--no-contour]

Examples:
    python plot3d.py "sin(sqrt(x**2 + y**2))"
    python plot3d.py "x**2 + y**2" --xmin -3 --xmax 3
    python plot3d.py "exp(-(x**2 + y**2)/2)" --no-contour
"""

import sys
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import cm
from mpl_toolkits.mplot3d import Axes3D


def parse_function(func_str):
    """将用户输入的函数字符串编译为可调用的 Python 函数。

    支持的运算符: +, -, *, /, **, sin, cos, tan, exp, log, sqrt, abs, pi
    变量: x, y

    示例输入:
        sin(sqrt(x**2 + y**2))
        x**2 + y**2
        sin(x) * cos(y)
        1 / (1 + x**2 + y**2)
        exp(-(x**2 + y**2) / 2)
        x**3 - 3*x*y**2
    """
    safe_globals = {
        "sin": np.sin,
        "cos": np.cos,
        "tan": np.tan,
        "exp": np.exp,
        "log": np.log,
        "sqrt": np.sqrt,
        "abs": np.abs,
        "pi": np.pi,
        "e": np.e,
        "sinh": np.sinh,
        "cosh": np.cosh,
        "tanh": np.tanh,
        "arcsin": np.arcsin,
        "arccos": np.arccos,
        "arctan": np.arctan,
    }

    def f(x, y):
        return eval(func_str, {"__builtins__": {}}, {**safe_globals, "x": x, "y": y})

    return f


def plot3d(
    func_str,
    x_range=(-5, 5),
    y_range=(-5, 5),
    resolution=200,
    colormap="viridis",
    show_contour=True,
):
    """绘制三维函数图像。

    Parameters
    ----------
    func_str : str
        函数表达式，如 "sin(sqrt(x**2 + y**2))"
    x_range : tuple
        x 轴范围 (min, max)
    y_range : tuple
        y 轴范围 (min, max)
    resolution : int
        网格分辨率
    colormap : str
        颜色映射方案
    show_contour : bool
        是否同时显示等高线图
    """
    f = parse_function(func_str)

    x = np.linspace(x_range[0], x_range[1], resolution)
    y = np.linspace(y_range[0], y_range[1], resolution)
    X, Y = np.meshgrid(x, y)

    try:
        Z = f(X, Y)
    except Exception as e:
        print(f"函数计算错误: {e}")
        return

    Z = np.nan_to_num(Z, nan=0.0, posinf=5.0, neginf=-5.0)

    if show_contour:
        fig = plt.figure(figsize=(14, 5))

        ax1 = fig.add_subplot(1, 2, 1, projection="3d")
        surf = ax1.plot_surface(X, Y, Z, cmap=colormap, edgecolor="none", alpha=0.9)
        ax1.set_xlabel("X")
        ax1.set_ylabel("Y")
        ax1.set_zlabel("Z")
        ax1.set_title(f"z = {func_str}")
        fig.colorbar(surf, ax=ax1, shrink=0.5, aspect=10)

        ax2 = fig.add_subplot(1, 2, 2)
        contour = ax2.contourf(X, Y, Z, levels=30, cmap=colormap)
        ax2.contour(X, Y, Z, levels=10, colors="white", linewidths=0.5)
        ax2.set_xlabel("X")
        ax2.set_ylabel("Y")
        ax2.set_title(f"z = {func_str} (contour)")
        fig.colorbar(contour, ax=ax2, shrink=0.8)
    else:
        fig = plt.figure(figsize=(10, 8))
        ax = fig.add_subplot(1, 1, 1, projection="3d")
        surf = ax.plot_surface(X, Y, Z, cmap=colormap, edgecolor="none", alpha=0.9)
        ax.set_xlabel("X")
        ax.set_ylabel("Y")
        ax.set_zlabel("Z")
        ax.set_title(f"z = {func_str}")
        fig.colorbar(surf, ax=ax, shrink=0.5, aspect=10)

    plt.tight_layout()
    plt.show()


EXAMPLES = [
    ("sin(sqrt(x**2 + y**2))", "ripple"),
    ("x**2 + y**2", "paraboloid"),
    ("sin(x) * cos(y)", "wave surface"),
    ("1 / (1 + x**2 + y**2)", "bell surface"),
    ("exp(-(x**2 + y**2) / 2)", "2D Gaussian"),
    ("x**3 - 3*x*y**2", "monkey saddle"),
    ("sin(x) + sin(y)", "sine sum"),
]


def print_help():
    print("Usage: python plot3d.py <expr> [--xmin N] [--xmax N] [--ymin N] [--ymax N] [--no-contour]")
    print()
    print("Examples:")
    for expr, name in EXAMPLES:
        print(f"  {expr:<32} -- {name}")
    print()
    print("Supported: +, -, *, /, **, sin, cos, tan, exp, log, sqrt, abs, pi, e")
    print("           sinh, cosh, tanh, arcsin, arccos, arctan")


def main():
    if len(sys.argv) > 1:
        # --- command-line mode ---
        if sys.argv[1] in ("-h", "--help"):
            print_help()
            return

        func_str = sys.argv[1]
        x_min, x_max = -5.0, 5.0
        y_min, y_max = -5.0, 5.0
        show_contour = True

        i = 2
        while i < len(sys.argv):
            arg = sys.argv[i]
            if arg == "--xmin" and i + 1 < len(sys.argv):
                x_min = float(sys.argv[i + 1]); i += 2
            elif arg == "--xmax" and i + 1 < len(sys.argv):
                x_max = float(sys.argv[i + 1]); i += 2
            elif arg == "--ymin" and i + 1 < len(sys.argv):
                y_min = float(sys.argv[i + 1]); i += 2
            elif arg == "--ymax" and i + 1 < len(sys.argv):
                y_max = float(sys.argv[i + 1]); i += 2
            elif arg == "--no-contour":
                show_contour = False; i += 1
            else:
                print(f"Unknown flag: {arg}")
                i += 1

        plot3d(func_str, x_range=(x_min, x_max), y_range=(y_min, y_max),
               show_contour=show_contour)
    else:
        # --- interactive mode ---
        print("=" * 50)
        print("  3D Function Plotter")
        print("=" * 50)
        print()
        print_help()

        try:
            func_str = input("\nEnter z = f(x, y): ").strip()
        except EOFError:
            func_str = ""
        if not func_str:
            func_str = "sin(sqrt(x**2 + y**2))"
            print(f"Using default: {func_str}")

        args = {"x_min": -5.0, "x_max": 5.0, "y_min": -5.0, "y_max": 5.0}
        for key, label in [("x_min", "x min"), ("x_max", "x max"),
                           ("y_min", "y min"), ("y_max", "y max")]:
            try:
                val = input(f"{label} (default {args[key]}): ").strip()
                if val:
                    args[key] = float(val)
            except (EOFError, ValueError):
                pass

        plot3d(func_str, x_range=(args["x_min"], args["x_max"]),
               y_range=(args["y_min"], args["y_max"]))


if __name__ == "__main__":
    main()
