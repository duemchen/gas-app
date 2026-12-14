from flask import Flask, jsonify, render_template
import paho.mqtt.client as mqtt
import json
import threading

app = Flask(__name__)

# Globale Variable für die MQTT-Daten (kein DB, nur RAM)
mqtt_data = []

# MQTT Callback - wird aufgerufen bei jeder neuen Nachricht
def on_message(client, userdata, msg):
    global mqtt_data
    try:
        # JSON parsen
        data = json.loads(msg.payload.decode())
        
        # Daten speichern (überschreibt alte Daten)
        mqtt_data = data
        
        print(f"✅ Empfangen: {len(data)} Einträge")
    except Exception as e:
        print(f"❌ Fehler: {e}")

# MQTT Client im Hintergrund starten
def start_mqtt():
    client = mqtt.Client()
    client.on_message = on_message
    client.connect("192.168.10.51", 1883, 60)
    client.subscribe("gas/tagesverbrauch")  # Dein Topic
    client.loop_forever()

# Route: Hauptseite
@app.route('/')
def index():
    return render_template('index.html')

# Route: API für die Daten (JSON)
@app.route('/api/data')
def get_data():
    return jsonify(mqtt_data)

if __name__ == '__main__':
    # MQTT im Hintergrund-Thread starten
    mqtt_thread = threading.Thread(target=start_mqtt, daemon=True)
    mqtt_thread.start()
    
    # Flask starten
    app.run(host='0.0.0.0', port=5000, debug=True)