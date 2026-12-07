
# Wireless Sensor Network MAC Protocol Simulator
# Simulation Configuration

# Network Configuration
NUM_NODES = 20
TOPOLOGY = "star"

# Simulation Settings
SIMULATION_TIME = 100  # seconds
PACKET_SIZE = 512      # bytes
PACKET_GENERATION_RATE = 0.5  # packets per second per node

# TDMA Protocol Settings
SLOT_DURATION = 0.02   # seconds
FRAME_DURATION = NUM_NODES * SLOT_DURATION
DUTY_CYCLE = 0.10      # 10% active time

# CSMA/CA Protocol Settings
INITIAL_BACKOFF = 0.01
MAX_BACKOFF = 0.32
MAX_RETRIES = 4
CCA_DURATION = 0.001  # Clear Channel Assessment

# Energy Model (in Joules)
INITIAL_ENERGY = 10.0
TX_ENERGY_PER_BYTE = 0.00005
RX_ENERGY_PER_BYTE = 0.00002
IDLE_ENERGY_PER_SECOND = 0.00001
SLEEP_ENERGY_PER_SECOND = 0.000001

# Packet Transmission Settings
TRANSMISSION_RATE = 250000  # bits per second
PROPAGATION_DELAY = 0.001   # seconds

# Random Seed (reproducible results)
RANDOM_SEED = 42

print("WSN MAC Simulator Configuration Loaded")
print(f"Number of Sensor Nodes: {NUM_NODES}")
print(f"Topology: {TOPOLOGY}")
print(f"Simulation Duration: {SIMULATION_TIME} seconds")
