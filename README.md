# Wireless-Final-Project
A few small programs designed to capture 802.11 probe requests and filter into csv

Step 1: sudo pip install scrapy
Step 2: sudo ip link set wlan1 down
sudo iw wlan1 set monitor none
sudo ip link set wlan1 up
Step 3: python capture.py
Step 4: Open new terminal if program stalls
Step 5: ./channel_hop

