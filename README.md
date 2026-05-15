# Custom Layer 2 Ethernet Chat

A lightweight peer-to-peer chat application built using Python and Scapy that communicates directly over the Data Link Layer (Layer 2).

This project bypasses the standard TCP/IP stack to demonstrate raw frame encapsulation and custom protocol design.

---

## 🚀 Overview

Most chat applications use TCP or UDP at the Transport Layer. This project operates at Layer 2 using custom Ethernet frames and a reserved experimental EtherType (`0x88B5`).

The application was developed and tested in a virtualized Linux environment using Open vSwitch (OVS).

---

## ✨ Key Features

- **Custom Protocol Header**
  - Uses a 4-byte header containing:
    - Version
    - Message Type
    - Payload Length

- **Layer 2 Communication**
  - Sends and receives frames using MAC addresses instead of IP addresses.

- **Real-Time Packet Sniffing**
  - Utilizes Scapy’s sniffing capabilities to monitor incoming traffic live.

- **Self-Filtering**
  - Ignores local outbound packets for a cleaner chat interface.

---

## 🛠️ Prerequisites

### Operating System
- Linux (Ubuntu recommended) -- or a Virtual Machine

### Required Software
- Python 3.8+
- Open vSwitch (OVS)
- Scapy

---

## 📦 Installation

Update packages:

```bash
sudo apt update
```

Install pip:

```bash
sudo apt install python3-pip
```

Install Scapy:

```bash
pip install scapy
```

---

## 📂 Project Structure

```text
.
├── sender.py
└── receiver.py
```

### Files

- `sender.py`
  - Encodes messages and injects raw Ethernet frames.

- `receiver.py`
  - Sniffs packets, decapsulates headers, and displays received messages.

---

## 🚦 How to Run

### 1. Identify Your Network Interface

Run:

```bash
ip link
```

Find the correct interface name (example: `eth0`) and update the `INTERFACE` variable in both scripts.

---

### 2. Start the Receiver

Open the first terminal window:

```bash
sudo python3 receiver.py
```

---

### 3. Start the Sender

Open a second terminal window (or another VM on the same virtual switch):

```bash
sudo python3 sender.py
```

---

## 🧠 Technical Details

### Custom Header Format

The protocol uses a 4-byte binary header encoded in Network Byte Order (Big-endian).

| Offset | Size    | Field    | Description                      |
|--------|---------|----------|----------------------------------|
| 0      | 1 Byte  | Version  | Protocol version (default: 1)   |
| 1      | 1 Byte  | Type     | Message type indicator           |
| 2      | 2 Bytes | Length   | Payload length                   |

---

## 🌐 Network Stack

- **EtherType:** `0x88B5`
  - Reserved for local/experimental use.

- **Addressing Method:**
  - Peer-to-peer communication via destination MAC addresses.

---

## 👤 Author

**Edgar Gerardo Martin Milan** 
Computer Science Student
