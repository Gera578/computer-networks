import threading
from scapy.all import *
import struct

# --- Network Configuration ---
INTERFACE = "eth0"
# Replace with your teammate's MAC address
DEST_MAC = "7c:ed:8d:ca:e0:36"
SRC_MAC = get_if_hwaddr(INTERFACE)

# 0x88B5 is reserved for local/experimental use
ETHER_TYPE = 0x88B5
HEADER_FORMAT = "!BBH"  # Version (1B), Type (1B), Length (2B)

def receive_messages():
    """Background worker to sniff and decode incoming Ethernet chat frames."""
    def process_packet(packet):
        # We only care about our custom EtherType and packets meant for us
        if packet.type == ETHER_TYPE and packet.dst == SRC_MAC:
            raw_payload = bytes(packet.payload)

            # Ensure packet is large enough to contain our 4-byte header
            if len(raw_payload) >= 4:
                version, msg_type, msg_len = struct.unpack(HEADER_FORMAT, raw_payload[:4])

                # Extract the message based on the length field in the header
                msg_bytes = raw_payload[4:4+msg_len]
                incoming_msg = msg_bytes.decode(errors='replace')

                # Print clean output
                print(f"\rPeer: {incoming_msg}\nYou: ", end="")

    # Sniff indefinitely on the specified interface
    sniff(iface=INTERFACE, prn=process_packet, store=0)

def main():
    print(f"--- Ethernet Chat Initialized ---")
    print(f"Source MAC: {SRC_MAC} -> Destination MAC: {DEST_MAC}")
    print("Type your message and press Enter.\n")

    # Start the receiving thread so it listens while you type
    rx_thread = threading.Thread(target=receive_messages, daemon=True)
    rx_thread.start()

    # Main loop for sending messages
    while True:
        try:
            msg = input("You: ")
            if not msg:
                continue

            version = 1
            msg_type = 1
            payload = msg.encode('utf-8')

            # Pack the 4-byte header
            header = struct.pack(HEADER_FORMAT, version, msg_type, len(payload))

            # Assemble the complete Ethernet frame
            # We append the raw bytes (header + payload) directly to the Ether layer
            frame = Ether(dst=DEST_MAC, src=SRC_MAC, type=ETHER_TYPE) / (header + payload)

            # sendp() sends packets at Layer 2 (Link Layer)
            sendp(frame, iface=INTERFACE, verbose=False)

        except (KeyboardInterrupt, SystemExit):
            print("\nExiting chat.")
            break

if __name__ == "__main__":
    main()
