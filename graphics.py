import matplotlib.pyplot as plt
import numpy as np
import settings
import extra

_artists = {}

def init_graphics(bar_count=10):
    bar_count = min(bar_count, settings.GENERATION_SIZE)
    fig, (ax_travel, ax_rank) = plt.subplots(1, 2, figsize=(12.0, 5.0))

    ax_travel.scatter(
        settings.coordinates[:, 0],
        settings.coordinates[:, 1],
        color="b",
        marker="v",
        s=50,
        zorder=2,
        label="Villes",
    )
    (travel_line,) = ax_travel.plot([], [], color="orange", linestyle="--", linewidth=1, zorder=1)
    ax_travel.set_title("Chemin du meilleur")
    ax_travel.legend(loc="upper right")

    positions = np.arange(bar_count)
    bars = ax_rank.bar(positions, np.zeros(bar_count), color="goldenrod")
    labels = [
        ax_rank.text(x, 0, "", ha="center", va="bottom", rotation=90, fontsize=10, color="black")
        for x in positions
    ]
    ax_rank.set_ylim(0, settings.max_y)
    ax_rank.set_xticks(positions)
    ax_rank.set_xlabel("Position dans la génération")
    ax_rank.set_ylabel("Distance")
    ax_rank.set_title("Classement de la génération")

    fig.tight_layout()

    _artists.update(
        fig=fig,
        ax_travel=ax_travel,
        travel_line=travel_line,
        ax_rank=ax_rank,
        bars=bars,
        labels=labels,
    )

def update_graphics(generation, distances, generation_number):
    travel = generation[0]
    if settings.REFUEL_EVERY:
        travel = extra.add_refuel(travel, settings.REFUEL_EVERY)
    final_travel = np.append(travel, travel[0])
    _artists["travel_line"].set_data(settings.coordinates[final_travel, 0], settings.coordinates[final_travel, 1])
    _artists["ax_travel"].set_title(f"Chemin du meilleur de la génération {generation_number}\nDistance : {distances[0]:.2f}")

    offset = settings.max_y * 0.01
    for bar, label, value in zip(_artists["bars"], _artists["labels"], distances):
        bar.set_height(value)
        label.set_y(value + offset)
        label.set_text(f"{value:.2f}")
    _artists["ax_rank"].set_title(f"Classement de la génération {generation_number}")

    fig = _artists["fig"]
    fig.canvas.draw_idle()
    fig.canvas.flush_events()
