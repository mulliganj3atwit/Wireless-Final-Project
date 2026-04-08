#!/bin/bash
IFACE="wlan1"
while true; do
    for chan in 1 2 3 4 5 6 7 8 9 10 11; do
        sudo iw dev $IFACE set channel $chan
        sleep 0.3
    done
done
