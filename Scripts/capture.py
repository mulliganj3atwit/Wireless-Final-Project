#Must install scapy: pip install scapy or pip3 install scapy
from scapy.all import *
import csv
import os
from datetime import datetime

#Set WLAN1 to monitor mode before running this script
INTERFACE = "wlan1"
OUTPUT_DIR = "captures"
os.makedirs(OUTPUT_DIR, exist_ok=True)


location = input("Enter capture location. NO SPACES: ")
timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M")
filename = f"{OUTPUT_DIR}/{location}_{timestamp}.csv"

#Write to csv
with open(filename, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["timestamp", "location", "src_mac", "ssid", "signal_strength", "mac_randomized"])

print(f"\nCapturing on {INTERFACE} at '{location}'")
print(f"Saving to {filename}")
print("Press Ctrl+C to stop\n")
#Filters Probe Requests
def handle_packet(pkt):
    if pkt.haslayer(Dot11ProbeReq):
        timestamp_now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        src_mac = pkt.addr2
        ssid = pkt.info.decode("utf-8", errors="ignore") if pkt.info else ""
        
        try:
            signal=pkt[RadioTap].dBm_AntSignal
        except:
            signal = "N/A"

        #Checks randization
        try:
            first_octet = int(src_mac.split(":")[0], 16)
            randomized = "yes" if (first_octet & 0x02) else "no"
        except:
            randomized = "unknown"

        print(f"  [{timestamp_now}] {src_mac} | SSID: '{ssid}' | Signal: {signal} dBm | Randomized: {randomized}")

        with open(filename, "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([timestamp_now, location, src_mac, ssid, signal, randomized])

try:
    sniff(iface=INTERFACE, prn=handle_packet, store=False)
except KeyboardInterrupt:
    print(f"\n Capture stopped. Data saved to {filename}")
