
from dataclasses import dataclass, field
from collections import deque

import config


@dataclass
class Packet:
    packet_id: int
    source_id: int
    generated_at: float
    size_bytes: int = config.PACKET_SIZE
    attempts: int = 0


@dataclass
class SensorNode:

    node_id: int
    initial_energy: float = config.INITIAL_ENERGY

    energy: float = field(init=False)
    packet_queue: deque = field(default_factory=deque)

    packets_generated: int = 0
    packets_delivered: int = 0
    packets_dropped: int = 0

    tx_energy_used: float = 0.0
    rx_energy_used: float = 0.0
    idle_energy_used: float = 0.0
    sleep_energy_used: float = 0.0

    def __post_init__(self):
        self.energy = self.initial_energy

    @property
    def is_alive(self):
        return self.energy > 0

    # --------------------------------
    # GENERAL ENERGY MANAGEMENT
    # --------------------------------

    def consume_energy(self, amount):

        if not self.is_alive:
            return False

        amount = max(0.0, amount)

        actual_amount = min(self.energy, amount)

        self.energy -= actual_amount
        self.energy = max(0.0, self.energy)

        return self.is_alive

    # --------------------------------
    # PACKET GENERATION
    # --------------------------------

    def generate_packet(self, packet_id, current_time):

        if not self.is_alive:
            return None

        packet = Packet(
            packet_id=packet_id,
            source_id=self.node_id,
            generated_at=current_time
        )

        self.packet_queue.append(packet)
        self.packets_generated += 1

        return packet

    def get_next_packet(self):

        if self.packet_queue:
            return self.packet_queue.popleft()

        return None

    # --------------------------------
    # TRANSMISSION ENERGY
    # --------------------------------

    def transmit(self, packet):

        if not self.is_alive:
            return False

        energy_used = (
            packet.size_bytes * config.TX_ENERGY_PER_BYTE
        )

        self.tx_energy_used += min(
            self.energy,
            energy_used
        )

        return self.consume_energy(energy_used)

    # --------------------------------
    # RECEPTION ENERGY
    # --------------------------------

    def receive(self, packet):

        if not self.is_alive:
            return False

        energy_used = (
            packet.size_bytes * config.RX_ENERGY_PER_BYTE
        )

        self.rx_energy_used += min(
            self.energy,
            energy_used
        )

        return self.consume_energy(energy_used)

    # --------------------------------
    # IDLE ENERGY
    # --------------------------------

    def idle(self, duration):

        if not self.is_alive:
            return False

        energy_used = (
            max(0.0, duration)
            * config.IDLE_ENERGY_PER_SECOND
        )

        self.idle_energy_used += min(
            self.energy,
            energy_used
        )

        return self.consume_energy(energy_used)

    # --------------------------------
    # SLEEP ENERGY
    # --------------------------------

    def sleep(self, duration):

        if not self.is_alive:
            return False

        energy_used = (
            max(0.0, duration)
            * config.SLEEP_ENERGY_PER_SECOND
        )

        self.sleep_energy_used += min(
            self.energy,
            energy_used
        )

        return self.consume_energy(energy_used)

    # --------------------------------
    # ENERGY SUMMARY
    # --------------------------------

    def get_energy_summary(self):

        return {
            "Node ID": self.node_id,
            "Initial Energy (J)": round(
                self.initial_energy, 6
            ),
            "Remaining Energy (J)": round(
                self.energy, 6
            ),
            "TX Energy (J)": round(
                self.tx_energy_used, 6
            ),
            "RX Energy (J)": round(
                self.rx_energy_used, 6
            ),
            "Idle Energy (J)": round(
                self.idle_energy_used, 6
            ),
            "Sleep Energy (J)": round(
                self.sleep_energy_used, 6
            ),
            "Total Energy Consumed (J)": round(
                self.initial_energy - self.energy, 6
            )
        }

    def __str__(self):

        return (
            f"Node {self.node_id} | "
            f"Energy: {self.energy:.6f} J | "
            f"Alive: {self.is_alive} | "
            f"Queued Packets: {len(self.packet_queue)}"
        )
