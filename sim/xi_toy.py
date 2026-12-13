"""Toy simulation for the Xi-metric.

This is a synthetic demonstration, not the EEG/fMRI protocol in the note.
It simulates 877 coupled double-well nodes on a ring graph, sweeps the
control parameter a, and computes the Xi score from the resulting activity.

The goal is to show how the metric behaves on a controlled toy system.
Nothing here is evidence for or against the theory of consciousness.
"""

import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


N_NODES = 877
CONTROL_VALUES = np.linspace(-1.0, 1.0, 21)
SEEDS = (7, 11)


def simulate(control, seed, steps=420, burn=220, dt=0.05, noise=0.06, coupling=0.35):
    """Simulate the toy network and return the post-burn samples."""
    rng = np.random.default_rng(seed)
    n = N_NODES

    # 6-regular ring graph: each node is coupled to its three nearest
    # neighbours on either side.
    neighbours = np.empty((n, 6), dtype=np.int64)
    index = np.arange(n)
    for offset in range(1, 4):
        neighbours[:, 2 * (offset - 1)] = (index + offset) % n
        neighbours[:, 2 * (offset - 1) + 1] = (index - offset) % n

    x = rng.normal(0.0, 0.1, n)
    samples = np.empty((n, steps - burn), dtype=np.float64)

    for step in range(steps):
        local_mean = x[neighbours].mean(axis=1)
        dx = -(x ** 3) + control * x + coupling * (local_mean - x)
        dx += noise * rng.normal(size=n)
        x = np.clip(x + dt * dx, -3.0, 3.0)
        if step >= burn:
            samples[:, step - burn] = x

    return samples


def xi_score(samples, alpha=0.15, beta=1.0, bins=16, epsilon=1e-6):
    """Compute H_i, s_i, I_i and Xi from a node-by-time sample matrix."""
    n = samples.shape[0]
    entropy = np.empty(n, dtype=np.float64)

    for node in range(n):
        counts, _ = np.histogram(samples[node], bins=bins)
        probability = counts / counts.sum()
        probability = probability[probability > 0]
        entropy[node] = -np.sum(probability * np.log(probability))

    weights = np.exp(-beta * entropy)
    weights /= weights.sum()

    correlation = np.corrcoef(samples)
    correlation = np.nan_to_num(correlation, nan=0.0, posinf=0.0, neginf=0.0)

    integration = 1.0 + alpha * (np.abs(correlation).sum(axis=1) - 1.0)
    xi = np.sum(weights * np.log(integration / (entropy + epsilon)))

    return xi, entropy, weights, integration


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--paper", action="store_true", help="write the light paper figure")
    args = parser.parse_args()

    order = []
    scores = []

    for control in CONTROL_VALUES:
        seed_order = []
        seed_xi = []
        for seed in SEEDS:
            samples = simulate(control, seed)
            xi, _, _, _ = xi_score(samples)
            seed_order.append(float(np.mean(np.abs(samples))))
            seed_xi.append(float(xi))
        order.append(np.mean(seed_order))
        scores.append(np.mean(seed_xi))
        print(f"a = {control:+.2f}   <|x|> = {order[-1]:.4f}   Xi = {scores[-1]:.4f}")

    order = np.asarray(order)
    scores = np.asarray(scores)

    if args.paper:
        plt.rcParams.update({
            "figure.facecolor": "white",
            "axes.facecolor": "white",
            "axes.edgecolor": "#333333",
            "axes.labelcolor": "#222222",
            "xtick.color": "#555555",
            "ytick.color": "#555555",
            "text.color": "#111111",
            "font.family": "DejaVu Sans",
            "font.size": 12,
            "axes.titlesize": 14,
            "axes.titleweight": "bold",
        })

        fig, axes = plt.subplots(2, 1, figsize=(7.4, 7.0), sharex=True, constrained_layout=True)
        fig.suptitle("Synthetic 877-node toy network", fontsize=13, fontweight="bold")

        axes[0].plot(CONTROL_VALUES, order, color="#4b5563", linewidth=2.2)
        axes[0].axvline(0.0, color="#999999", linestyle="--", linewidth=1)
        axes[0].set_title("Order parameter")
        axes[0].set_ylabel("mean |x|")
        axes[0].grid(alpha=0.25, color="#cccccc")

        axes[1].plot(CONTROL_VALUES, scores, color="#0F7A52", linewidth=2.4)
        axes[1].axvline(0.0, color="#999999", linestyle="--", linewidth=1)
        axes[1].set_title("Stability score")
        axes[1].set_xlabel("control parameter a")
        axes[1].set_ylabel("Xi")
        axes[1].grid(alpha=0.25, color="#cccccc")

        output = Path(__file__).resolve().parent / "figures" / "xi_bifurcation_light.png"
        output.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(output, dpi=220, facecolor="white")
        print(f"saved {output}")
        return

    plt.rcParams.update({
        "figure.facecolor": "#0f1216",
        "axes.facecolor": "#0f1216",
        "axes.edgecolor": "#2a3038",
        "axes.labelcolor": "#c3c8ce",
        "xtick.color": "#7f8792",
        "ytick.color": "#7f8792",
        "text.color": "#e7e9ec",
        "font.family": "DejaVu Sans",
        "font.size": 11,
        "axes.titlesize": 13,
        "axes.titleweight": "bold",
    })

    fig, axes = plt.subplots(1, 2, figsize=(12.8, 6.4), constrained_layout=True)
    fig.suptitle("Toy model on synthetic data (877 coupled nodes)",
                 fontsize=15, fontweight="bold", color="#e7e9ec")

    axes[0].plot(CONTROL_VALUES, order, color="#8b95a3", linewidth=2.2)
    axes[0].axvline(0.0, color="#3a424c", linestyle="--", linewidth=1)
    axes[0].set_title("Order parameter")
    axes[0].set_xlabel("control parameter a")
    axes[0].set_ylabel("mean |x|")
    axes[0].grid(alpha=0.15, color="#3a424c")

    axes[1].plot(CONTROL_VALUES, scores, color="#3DDC97", linewidth=2.4)
    axes[1].axvline(0.0, color="#3a424c", linestyle="--", linewidth=1)
    axes[1].set_title("Stability score")
    axes[1].set_xlabel("control parameter a")
    axes[1].set_ylabel("Xi")
    axes[1].grid(alpha=0.15, color="#3a424c")

    output = Path(__file__).resolve().parent / "figures" / "xi_bifurcation.png"
    output.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output, dpi=180, facecolor=fig.get_facecolor())
    print(f"saved {output}")


if __name__ == "__main__":
    main()
