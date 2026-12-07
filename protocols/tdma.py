
import config
import math


class TDMAMAC:

    def __init__(self):
        self.latencies = []
        self.scheduled_nodes = set()
        self.active_nodes = set()

    def get_next_slot(self, node_id, current_time):

        frame = config.FRAME_DURATION
        offset = (node_id - 1) * config.SLOT_DURATION

        frame_number = max(
            0,
            math.ceil((current_time - offset) / frame)
        )

        slot_time = frame_number * frame + offset

        if slot_time < current_time - 1e-9:
            slot_time += frame

        return max(current_time, slot_time)

    def schedule_node(self, simulator, node, current_time):

        if not node.is_alive:
            return

        if not node.packet_queue:
            return

        if node.node_id in self.scheduled_nodes:
            return

        if node.node_id in self.active_nodes:
            return

        slot_time = self.get_next_slot(
            node.node_id,
            current_time
        )

        scheduled = simulator.schedule_event(
            slot_time,
            "tdma_transmit",
            node.node_id
        )

        if scheduled:
            self.scheduled_nodes.add(node.node_id)

    def on_packet_generated(
        self, simulator, node, packet, current_time
    ):

        self.schedule_node(
            simulator, node, current_time
        )

    def on_event(
        self, simulator, event_type, node, packet, current_time
    ):

        if node is None:
            return

        # Start packet transmission
        if event_type == "tdma_transmit":

            self.scheduled_nodes.discard(node.node_id)

            if not node.is_alive or not node.packet_queue:
                return

            packet = node.packet_queue[0]

            transmission_time = (
                packet.size_bytes * 8
                / config.TRANSMISSION_RATE
            )

            total_time = (
                transmission_time
                + config.PROPAGATION_DELAY
            )
            print(
                "TDMA CHECK:",
                "Transmission =", transmission_time,
                "Total =", total_time,
                "Slot =", config.SLOT_DURATION
            )
            # Check whether packet fits in its slot
            if total_time > config.SLOT_DURATION + 1e-9:

                node.get_next_packet()
                node.packets_dropped += 1
                simulator.total_dropped += 1

                self.schedule_node(
                    simulator, node, current_time
                )
                return

            # Consume sleep energy while waiting
            waiting_time = max(
                0.0,
                current_time - packet.generated_at
            )

            node.sleep(waiting_time)

            if not node.is_alive:

                node.get_next_packet()
                node.packets_dropped += 1
                simulator.total_dropped += 1
                return

            # Remove packet from queue
            node.get_next_packet()

            # Consume transmission energy
            node.transmit(packet)

            self.active_nodes.add(node.node_id)

            completion_time = current_time + total_time

            scheduled = simulator.schedule_event(
                completion_time,
                "tdma_complete",
                node.node_id,
                packet
            )
            print(
                "TDMA COMPLETION:",
                "current =", current_time,
                "completion =", completion_time,
                "scheduled =", scheduled
            )

            if not scheduled:

                self.active_nodes.discard(node.node_id)
                node.packets_dropped += 1
                simulator.total_dropped += 1

        # Complete packet transmission
        elif event_type == "tdma_complete":

            self.active_nodes.discard(node.node_id)

            if node.is_alive:

                node.packets_delivered += 1
                simulator.total_delivered += 1

                self.latencies.append(
                    current_time - packet.generated_at
                )

            else:

                node.packets_dropped += 1
                simulator.total_dropped += 1

            # Schedule the next waiting packet
            self.schedule_node(
                simulator, node, current_time
            )
