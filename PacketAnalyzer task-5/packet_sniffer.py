from scapy.all import sniff
from scapy.layers.inet import IP, TCP, UDP

def packet_callback(packet):
    print("\n=== Packet Captured ===")

    if packet.haslayer(IP):
        ip_layer = packet[IP]
        print(f"Source IP: {ip_layer.src}")
        print(f"Destination IP: {ip_layer.dst}")
        print(f"Protocol: {ip_layer.proto}")

    if packet.haslayer(TCP):
        print("Protocol Type: TCP")

    elif packet.haslayer(UDP):
        print("Protocol Type: UDP")

    print("-----------------------")

print("Packet Sniffer Started (Press Ctrl+C to Stop)")
print("Use only on authorized networks.\n")

sniff(prn=packet_callback, count=10)