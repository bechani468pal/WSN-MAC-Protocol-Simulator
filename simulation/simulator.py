
import heapq
import random
import itertools

import config
from simulation.node import SensorNode


class NetworkSimulator:

    def __init__(self, num_nodes=config.NUM_NODES):

        self.num_nodes = num_nodes
        self.simulation_time = config.SIMULATION_TIME

        # Create sensor nodes
        self.nodes = [
            SensorNode(node_id=i + 1)
            for i in range(num_nodes)
        ]

        # Discrete-event priority queue
        self.event_queue = []
        self.event_counter = itertools.count()

        # Simulation clock
        self.current_time = 0.0

        # Packet tracking
        self.packet_counter = 0
        self.total_generated = 0
        self.total_delivered = 0
        self.total_dropped = 0
        self.event_counts = {
    "packet_generation": 0,
    "tdma_transmit": 0,
    "tdma_complete": 0
}

        # Reproducible random behaviour
        self.random = random.Random(config.RANDOM_SEED)

    # ----------------------------------
    # EVENT SCHEDULING
    # ----------------------------------

    def schedule_event(
        self,
        event_time,
        event_type,
        node_id=None,
        packet=None
    ):

        event_time = float(event_time)

        # Reject events outside simulation duration
        if event_time > self.simulation_time:
            return False

        # Reject events scheduled in the past
        if event_time < self.current_time:
            return False

        event = (
            event_time,
            next(self.event_counter),
            event_type,
            node_id,
            packet
        )

        heapq.heappush(self.event_queue, event)

        return True

    # ----------------------------------
    # PACKET GENERATION
    # ----------------------------------

    def generate_packet(self, node):

        if not node.is_alive:
            return None

        self.packet_counter += 1

        packet = node.generate_packet(
            self.packet_counter,
            self.current_time
        )

        if packet is not None:
            self.total_generated += 1

        return packet

    # ----------------------------------
    # SCHEDULE PACKET ARRIVALS
    # ----------------------------------

    def schedule_packet_generation(self, node):

        if not node.is_alive:
            return

        delay = self.random.expovariate(
            config.PACKET_GENERATION_RATE
        )

        next_time = self.current_time + delay

        self.schedule_event(
            next_time,
            "packet_generation",
            node.node_id
        )

    # ----------------------------------
    # PROCESS EVENTS
    # ----------------------------------

    def process_event(self, event):

        (
            event_time,
            _,
            event_type,
            node_id,
            packet
        ) = event

        self.current_time = event_time
        if event_type in self.event_counts:
            self.event_counts[event_type] += 1

        node = None

        if node_id is not None:

            if not 1 <= node_id <= self.num_nodes:
                return

            node = self.nodes[node_id - 1]

        # Packet generation event
        if event_type == "packet_generation":

            if node is None or not node.is_alive:
                return

            packet = self.generate_packet(node)

            if packet is not None:

                self.protocol.on_packet_generated(
                    self,
                    node,
                    packet,
                    self.current_time
                )

            self.schedule_packet_generation(node)

        # MAC protocol event
        else:

            self.protocol.on_event(
                self,
                event_type,
                node,
                packet,
                self.current_time
            )

    # ----------------------------------
    # FINAL PACKET ACCOUNTING
    # ----------------------------------

    def finalize_packets(self):

        # Count packets that remain unfinished
        # at the end of the simulation.

        for node in self.nodes:

            outstanding = (
                node.packets_generated
                - node.packets_delivered
                - node.packets_dropped
            )

            if outstanding > 0:

                node.packets_dropped += outstanding

                self.total_dropped += outstanding

        # Synchronize delivery count
        self.total_delivered = sum(
            node.packets_delivered
            for node in self.nodes
        )

        # Ensure packet accounting is consistent
        self.total_generated = sum(
            node.packets_generated
            for node in self.nodes
        )

    # ----------------------------------
    # RUN SIMULATION
    # ----------------------------------

    def run(self, protocol):

        self.protocol = protocol

        print("\n================================")
        print("WIRELESS SENSOR NETWORK SIMULATOR")
        print("================================")

        print(f"Sensor Nodes: {self.num_nodes}")
        print(f"Topology: {config.TOPOLOGY}")
        print(f"Simulation Duration: {self.simulation_time} seconds")

        # Schedule initial packet generation
        for node in self.nodes:

            self.schedule_packet_generation(node)

        print("\nStarting discrete-event simulation...")

        processed_events = 0

        # Process events in chronological order
        while self.event_queue:

            event = heapq.heappop(self.event_queue)

            event_time = event[0]

            if event_time > self.simulation_time:
                break

            self.process_event(event)

            processed_events += 1

        # Advance clock to configured simulation horizon
        self.current_time = self.simulation_time

        # Account for unfinished packets
        self.finalize_packets()

        # ----------------------------------
        # SIMULATION SUMMARY
        # ----------------------------------

        print("\n================================")
        print("SIMULATION COMPLETED")
        print("================================")

        print(f"Processed Events: {processed_events}")
        print(f"Simulation Time: {self.current_time:.2f} seconds")

        print(f"Total Sensor Nodes: {self.num_nodes}")

        print(f"Packets Generated: {self.total_generated}")
        print(f"Packets Delivered: {self.total_delivered}")
        print(f"Packets Dropped: {self.total_dropped}")

        print("\nEvent Diagnostic:")
        print(self.event_counts)

        print("\nPacket Accounting Check:")

        print(
            "Generated = Delivered + Dropped:",
            self.total_generated ==
            self.total_delivered + self.total_dropped
        )

        return {

            "generated": self.total_generated,

            "delivered": self.total_delivered,

            "dropped": self.total_dropped,

            "nodes": self.nodes,

            "simulation_time": self.simulation_time,

            "processed_events": processed_events

        }
