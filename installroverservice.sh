#!/bin/bash

# tipp wenn windows zeilenenden
# sed -i 's/\r$//' mein_skript.sh


echo "Installiere Service";
sudo rm /lib/systemd/system/gas-app.service
sudo ln -sf /home/pi/gas-app/gas-app.service /lib/systemd/system/gas-app.service 
sudo chmod +x /home/pi/gas-app/app.py
sudo systemctl daemon-reload
sudo systemctl enable gas-app.service
sudo systemctl start gas-app.service
sudo systemctl status gas-app.service