
import random
import config


class CSMACA:

    def __init__(self):

        self.latencies = []
        self.channel_busy_until = 0.0

        self.random = random.Random(config.RANDOM_SEED)

        # Track dropped packets using unique packet IDs
        self.dropped_packets = set()

    # ----------------------------------
    # PACKET GENERATION
    # ----------------------------------

    def on_packet_generated(
        self, simulator, node, packet, current_time
    ):

        simulator.schedule_event(
            current_time,
            "csma_attempt",
            node.node_id,
            packet
        )

    # ----------------------------------
    # PACKET DROP HANDLING
    # ----------------------------------

    def drop_packet(self, simulator, node, packet):

        # Prevent duplicate packet drops
        if packet.packet_id in self.dropped_packets:
            return

        self.dropped_packets.add(packet.packet_id)

        # Remove packet from queue if present
        if packet in node.packet_queue:
            node.packet_queue.remove(packet)

        node.packets_dropped += 1
        simulator.total_dropped += 1

    # ----------------------------------
    # MAC EVENT PROCESSING
    # ----------------------------------

    def on_event(
        self, simulator, event_type, node, packet, current_time
    ):

        if node is None or packet is None:
            return

        # Ignore previously dropped packets
        if packet.packet_id in self.dropped_packets:
            return

        # ----------------------------------
        # CSMA TRANSMISSION ATTEMPT
        # ----------------------------------

        if event_type == "csma_attempt":

            if not node.is_alive:

                self.drop_packet(
                    simulator, node, packet
                )

                return

            # Clear Channel Assessment
            node.idle(config.CCA_DURATION)

            if not node.is_alive:

                self.drop_packet(
                    simulator, node, packet
                )

                return

            # Check whether channel is busy
            if current_time < self.channel_busy_until:

                packet.attempts += 1

                # Maximum retry limit
                if packet.attempts > config.MAX_RETRIES:

                    self.drop_packet(
                        simulator, node, packet
                    )

                    return

                # Exponential random backoff
                backoff_limit = min(
                    config.MAX_BACKOFF,
                    config.INITIAL_BACKOFF *
                    (2 ** packet.attempts)
                )

                backoff = self.random.uniform(
                    config.INITIAL_BACKOFF,
                    backoff_limit
                )

                simulator.schedule_event(
                    current_time + backoff,
                    "csma_attempt",
                    node.node_id,
                    packet
                )

                return

            # ----------------------------------
            # CHANNEL AVAILABLE
            # ----------------------------------

            if packet not in node.packet_queue:
                return

            node.packet_queue.remove(packet)

            # Transmit packet
            node.transmit(packet)

            if not node.is_alive:

                self.drop_packet(
                    simulator, node, packet
                )

                return

            # Calculate transmission duration
            transmission_time = (
                packet.size_bytes * 8
                / config.TRANSMISSION_RATE
            )

            completion_time = (
                current_time
                + transmission_time
                + config.PROPAGATION_DELAY
            )

            # Reserve wireless channel
            self.channel_busy_until = completion_time

            # Schedule transmission completion
            simulator.schedule_event(
                completion_time,
                "csma_complete",
                node.node_id,
                packet
            )

        # ----------------------------------
        # TRANSMISSION COMPLETION
        # ----------------------------------

        elif event_type == "csma_complete":

            if not node.is_alive:

                self.drop_packet(
                    simulator, node, packet
                )

                return

            # Record successful delivery
            simulator.total_delivered += 1
            node.packets_delivered += 1

            latency = (
                current_time - packet.generated_at
            )

            self.latencies.append(latency)
