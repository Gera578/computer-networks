import struct
from scapy.all import *
# --- Configuration ---
INTERFACE = "eth0"
ETHER_TYPE = 0x88B5
HEADER_FORMAT = "!BBH"  # Matches your sender: Version (1B), Type (1B), Length (2B)
SRC_MAC = get_if_hwaddr(INTERFACE)
def process_packet(packet):
    #if packet.src == SRC_MAC:
        #return
    # 1. Filter out traffic we don't care about
    if packet.type != ETHER_TYPE:
        return

    # 2. Extract the raw byte payload following the Ethernet header
    raw_bytes = bytes(packet.payload)

    # 3. Guard check: Ensure we have at least the 4-byte header
    if len(raw_bytes) < 4:
        print("[⚠️ Error] Received malformed frame: Payload too short for header.")
        return

    # 4. Unpack the custom header fields
    version, msg_type, msg_len = struct.unpack(HEADER_FORMAT, raw_bytes[:4])

    # 5. Slice out the message data using the length field from the header
    payload_data = raw_bytes[4 : 4 + msg_len]
    try:
        message = payload_data.decode('utf-8')
    except UnicodeDecodeError:
        message = payload_data.decode('utf-8', errors='replace')

    # 6. Display the extracted data (Great for your final project demo)
    print(f"\n📥 [Incoming Raw Frame]")
    print(f"|-- Source MAC:      {packet.src}")
    print(f"|-- Destination MAC: {packet.dst}")
    print(f"|-- Custom Header -> Version: {version} | Type: {msg_type} | Length Field: {msg_len}")
    print(f"|-- Decoded Message: {message}")
    print("-" * 50)

def main():
    print(f"=== Custom Ethernet Receiver Active ===")
    print(f"Listening on interface: {INTERFACE}")
    print(f"Filtering for EtherType: 0x{ETHER_TYPE:04X}")
    print("Waiting for frames...\n")

    # Start sniffing. store=0 ensures memory isn't filled up over time.
    sniff(iface=INTERFACE, prn=process_packet, store=0)

if __name__ == "__main__":
    main()