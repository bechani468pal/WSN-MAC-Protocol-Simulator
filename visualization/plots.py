
import os
import matplotlib.pyplot as plt


def plot_comparison(summary_data, energy_data):

    os.makedirs("results", exist_ok=True)

    metrics = [
        ("Throughput (kbps)", "Throughput Comparison"),
        ("Average Latency (ms)", "Average Latency Comparison"),
        ("Packet Delivery Ratio (%)", "Packet Delivery Ratio"),
        ("Average Energy per Node (J)", "Average Energy Consumption")
    ]

    protocols = [item["Protocol"] for item in summary_data]

    # First graph: Four-metric dashboard
    fig, axes = plt.subplots(2, 2, figsize=(12, 9))

    for ax, (metric, title) in zip(axes.flat, metrics):

        values = [item[metric] for item in summary_data]

        ax.bar(protocols, values)
        ax.set_title(title)
        ax.set_ylabel(metric)
        ax.grid(axis="y", alpha=0.3)

    fig.suptitle("WSN MAC Protocol Performance Comparison")
    plt.tight_layout()

    fig.savefig("results/comparison_dashboard.png", dpi=300)

    # Second graph: Energy per node
    fig2, ax = plt.subplots(figsize=(12, 6))

    for protocol in protocols:

        data = [
            item for item in energy_data
            if item["Protocol"] == protocol
        ]

        node_ids = [item["Node ID"] for item in data]
        energy = [item["Energy Consumed (J)"] for item in data]

        ax.plot(
            node_ids,
            energy,
            marker="o",
            label=protocol
        )

    ax.set_title("Energy Consumption Per Sensor Node")
    ax.set_xlabel("Sensor Node ID")
    ax.set_ylabel("Energy Consumed (J)")
    ax.legend()
    ax.grid(alpha=0.3)

    plt.tight_layout()

    fig2.savefig("results/per_node_energy.png", dpi=300)

    # Display both windows together
    plt.show()

    plt.close("all")

    print("Both performance graphs saved successfully!")
