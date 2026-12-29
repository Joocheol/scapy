"""Verify the local Scapy installation without accessing the network."""

import sys
import scapy

if __name__ == "__main__":
    print(f"Python: {sys.version.split()[0]}")
    print(f"Scapy: {scapy.__version__}")
