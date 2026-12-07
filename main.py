
import os
import csv

from simulation.simulator import NetworkSimulator
from protocols.tdma import TDMAMAC
from protocols.csma_ca import CSMACA
from metrics.performance import calculate_metrics
from visualization.plots import plot_comparison


def main():

    os.makedirs("results", exist_ok=True)

    summary_results = []
    energy_results = []

    # TDMA Simulation
    print("\n========== TDMA SIMULATION ==========")

    tdma_protocol = TDMAMAC()
    tdma_simulator = NetworkSimulator()

    tdma_result = tdma_simulator.run(tdma_protocol)

    summary, energy = calculate_metrics(
        tdma_result, "TDMA", tdma_protocol.latencies
    )

    summary_results.append(summary)
    energy_results.extend(energy)

    # CSMA/CA Simulation
    print("\n========== CSMA/CA SIMULATION ==========")

    csma_protocol = CSMACA()
    csma_simulator = NetworkSimulator()

    csma_result = csma_simulator.run(csma_protocol)

    summary, energy = calculate_metrics(
        csma_result, "CSMA/CA", csma_protocol.latencies
    )

    summary_results.append(summary)
    energy_results.extend(energy)

    # Save performance summary
    with open(
        "results/performance_summary.csv",
        "w",
        newline=""
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=summary_results[0].keys()
        )

        writer.writeheader()
        writer.writerows(summary_results)

    # Save node energy results
    with open(
        "results/node_energy_consumption.csv",
        "w",
        newline=""
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=energy_results[0].keys()
        )

        writer.writeheader()
        writer.writerows(energy_results)

    # Display comparison
    print("\n========== FINAL COMPARISON ==========")

    for result in summary_results:
        for key, value in result.items():
            print(f"{key}: {value}")
        print("----------------------------")

    # Generate graphs
    plot_comparison(summary_results, energy_results)

    print("\nWSN MAC SIMULATOR COMPLETED!")
    print("Results saved in the results folder.")


if __name__ == "__main__":
    main()
