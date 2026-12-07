
import config


def calculate_metrics(result, protocol_name, latencies):

    nodes = result["nodes"]

    generated = result["generated"]
    delivered = result["delivered"]
    dropped = result["dropped"]

    simulation_time = config.SIMULATION_TIME

    # Throughput in kilobits per second
    throughput = (
        delivered * config.PACKET_SIZE * 8
    ) / (simulation_time * 1000)

    # Average packet latency in milliseconds
    average_latency = (
        sum(latencies) / len(latencies) * 1000
        if latencies else 0
    )

    # Packet delivery ratio
    packet_delivery_ratio = (
        delivered / generated * 100
        if generated else 0
    )

    # Energy consumed by each sensor node
    energy_data = []

    for node in nodes:

        energy_consumed = (
            node.initial_energy - node.energy
        )

        energy_data.append({
            "Protocol": protocol_name,
            "Node ID": node.node_id,
            "Energy Consumed (J)": round(
                energy_consumed, 6
            ),
            "Remaining Energy (J)": round(
                node.energy, 6
            )
        })

    total_energy = sum(
        node.initial_energy - node.energy
        for node in nodes
    )

    average_energy = total_energy / len(nodes)

    summary = {
        "Protocol": protocol_name,
        "Generated Packets": generated,
        "Delivered Packets": delivered,
        "Dropped Packets": dropped,
        "Throughput (kbps)": round(throughput, 4),
        "Average Latency (ms)": round(average_latency, 4),
        "Packet Delivery Ratio (%)": round(
            packet_delivery_ratio, 2
        ),
        "Total Energy Consumed (J)": round(
            total_energy, 6
        ),
        "Average Energy per Node (J)": round(
            average_energy, 6
        )
    }

    return summary, energy_data
