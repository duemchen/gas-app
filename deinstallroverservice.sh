#!/bin/bash

# tipp wenn windows zeilenenden 
# sed -i 's/\r$//' mein_skript.sh

echo "Deinstalliere Service";
sudo systemctl daemon-reload
sudo systemctl stop gas-app.service
sudo systemctl disable gas-app.service
sudo systemctl daemon-reload
sudo rm /lib/systemd/system/gas-app.service
sudo systemctl status gas-app.service