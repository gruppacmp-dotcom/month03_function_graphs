import numpy as np
import matplotlib.pyplot as plt
import os




def linear(x, k, b):
    """Plot a linear function.
    Args: x (list) k (float) b (float).
    Returns: None"""
    plt.figure()
    nums = np.array(x)
    out = k * nums + b
    plt.plot(nums, out)
    plt.xlabel("Input")
    plt.ylabel("Output")
    plt.title("Linear function")
    plt.savefig("figures/01_linear.png")


def quadratic(x, a):
    """Plot a quadratic function.
    Args: x (list) a (float).
    Returns: None"""
    plt.figure()
    nums = np.array(x)
    out = a * nums * nums
    plt.plot(nums, out)
    plt.xlabel("Input")
    plt.ylabel("Output")
    plt.title("Quadratic function")
    plt.savefig("figures/02_parabola.png")


def coefficient_series(steps, slopes, platform):
    """Plot a series of lines with different slope coefficients.
    Args: steps (list) slopes (list) platform (float).
    Returns: None"""
    plt.figure()
    nums = np.array(steps)
    for k in slopes:
        y = k * nums + platform
        plt.plot(nums, y, label=f"k = {k}")
    plt.legend()
    plt.xlabel("Steps forward")
    plt.ylabel("Height")
    plt.title("Slope knob: same shift, different slopes")
    plt.savefig("figures/03_series.png")


def func_loss(start, rate, steps):
    """Plot a loss curve.
    Args: start (float) rate (float) steps (int).
    Returns: None"""
    plt.figure()
    current = start
    losses = []
    xs = list(range(steps))
    for _ in range(steps):
        losses.append(current)
        current = current - rate * current
    plt.plot(xs, losses)
    plt.xlabel("Iteration")
    plt.ylabel("Loss")
    plt.title("Loss curve")
    plt.savefig("figures/04_losses.png")


def plot_gallery():
    """Build all four gallery figures."""
    steps_line = [2, 3, 4, 5]
    slope_line = 11
    platform_line = 3
    linear(steps_line, slope_line, platform_line)

    steps_parab = list(range(10))
    n_parab = 4
    quadratic(steps_parab, n_parab)

    steps_series = [x for x in range(7) if x % 2 == 0]
    slope = [-5, -3, 1, 4, 6]
    platform = 7
    coefficient_series(steps_series, slope, platform)

    start = 100
    rate = 0.01
    steps = 100
    func_loss(start, rate, steps)

    plt.show()


if __name__ == "__main__":
    os.makedirs("figures", exist_ok=True)
    plot_gallery()
