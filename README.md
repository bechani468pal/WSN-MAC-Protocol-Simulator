
# Wireless Sensor Network MAC Protocol Simulator

## 1. Introduction

The Wireless Sensor Network (WSN) MAC Protocol Simulator is a Python-based discrete-event simulation tool designed to evaluate and compare different Medium Access Control (MAC) protocols.

The project simulates sensor nodes competing for wireless channel access and evaluates their performance based on throughput, latency, packet delivery ratio, and energy consumption.

## 2. Objectives

- Simulate a wireless sensor network with 20 sensor nodes.
- Implement a custom TDMA-based duty-cycled MAC protocol.
- Implement an unslotted CSMA/CA baseline protocol.
- Evaluate network performance using different metrics.
- Visualize and compare protocol performance.

## 3. Technologies Used

- Python 3
- NumPy
- Matplotlib
- CSV
- Heapq
- Random

## 4. Network Configuration

- Number of sensor nodes: 20
- Network topology: Star
- Simulation duration: 100 seconds
- Packet size: 512 bytes
- Initial node energy: 10 Joules

## 5. Implemented Protocols

### TDMA (Time Division Multiple Access)

TDMA assigns individual transmission slots to sensor nodes. Nodes use scheduled access and sleep periods to reduce unnecessary energy consumption.

### CSMA/CA (Carrier Sense Multiple Access with Collision Avoidance)

CSMA/CA uses carrier sensing, random backoff, and retransmission attempts to manage channel contention.

## 6. Performance Metrics

The simulator evaluates:

1. Throughput (kbps)
2. Average Latency (ms)
3. Packet Delivery Ratio (%)
4. Energy Consumption per Node (Joules)

## 7. Project Structure

- config.py - Simulation configuration
- main.py - Main execution program
- simulation/ - Sensor nodes and simulation engine
- protocols/ - TDMA and CSMA/CA implementations
- metrics/ - Performance calculations
- visualization/ - Graph generation
- results/ - Simulation results and graphs

## 8. How to Run

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

Run the simulator:

```bash
python main.py
```

## 9. Output Files

The results folder contains:

- performance_summary.csv
- node_energy_consumption.csv
- comparison_dashboard.png
- per_node_energy.png


## 10. Simulation Results

The simulator was executed with 20 sensor nodes
over a 100-second simulation period.

### Performance Comparison

| Metric | TDMA | CSMA/CA |
|---|---:|---:|
| Generated Packets | 951 | 951 |
| Delivered Packets | 917 | 951 |
| Dropped Packets | 34 | 0 |
| Throughput (kbps) | 37.5603 | 38.953 |
| Average Latency (ms) | 100.0562 | 21.9975 |
| Packet Delivery Ratio (%) | 96.42 | 100 |

### Observations

- CSMA/CA achieved higher throughput in this simulation.
- CSMA/CA recorded lower average latency.
- CSMA/CA achieved a higher packet delivery ratio.
- Energy consumption is compared separately using the per-node energy graph.

The results represent a simplified simulation model.


## 11. Conclusion

This project demonstrates the simulation and comparative evaluation of two MAC protocols in a wireless sensor network.

The performance results help understand the trade-offs between channel access, packet delivery, latency, and energy efficiency.

## 12. Future Enhancements

- Implement IEEE 802.15.4-inspired mechanisms.
- Add mesh network topology.
- Improve collision modelling.
- Introduce more realistic duty cycling.
- Add interactive performance dashboards.
