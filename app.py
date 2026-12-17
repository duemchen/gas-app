from flask import Flask, jsonify, render_template, abort, request
import paho.mqtt.client as mqtt
import json
import threading

app = Flask(__name__)

#  Globale Variable für die MQTT-Daten (kein DB, nur RAM)
mqtt_data = {}

# Liste aller Topics, auf die du reagieren willst
TOPICS = [
    "gas/tagesverbrauch",
    "gas/tage/avg",
    "gas/tage/0",
    "gas/tage/1",
    "gas/tage/2",
    "gas/tage/3",
    "gas/tage/4",
    "gas/tage/5",
    "gas/tage/6",
]


# MQTT Callback - wird aufgerufen bei jeder neuen Nachricht
def on_message(client, userdata, msg):
    global mqtt_data
    try:
        # JSON parsen
        data = json.loads(msg.payload.decode())

        # Daten unter dem Topic-Namen speichern
        mqtt_data[msg.topic] = data
        #print(f"✅ [{msg.topic}] Empfangen: {data}")
    except Exception as e:
        print(f"❌ Fehler bei Topic {msg.topic}: {e}")


# MQTT Client im Hintergrund starten
def start_mqtt():
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
    client.on_message = on_message
    client.connect("192.168.10.51", 1883, 60)
    # Alle Topics auf einmal abonnieren
    for topic in TOPICS:
        client.subscribe(topic)
        #print(f"📡 Abonniere: {topic}")

    client.loop_forever()


# Route: Hauptseite
@app.route('/')
def index():
    return render_template('index.html')


# Route: API für die Daten (JSON)
@app.route('/api/data')
def get_topic_data():
    topic = request.args.get('topic')
    #print(f"\n🔍 API-Anfrage für Topic: '{topic}'")
    #print(f"📊 Verfügbare Topics in mqtt_data: {list(mqtt_data.keys())}")

    if topic:
        if topic in mqtt_data:
            data = mqtt_data[topic]
            #print(f"✅ Topic gefunden! Typ: {type(data).__name__}")
            # Debug: Zeige die ersten Elemente
            if isinstance(data, list) and len(data) > 0:
                #print(f"   Erstes Element: {data[0]}")
                #print(f"   Anzahl Elemente: {len(data)}")
                pass
            return jsonify(mqtt_data[topic])
        else:
            jsonify([])
    else:
        # Kein Topic angegeben -> alle Daten zurückgeben
        return jsonify(mqtt_data)


if __name__ == '__main__':
    # MQTT im Hintergrund-Thread starten
    mqtt_thread = threading.Thread(target=start_mqtt, daemon=True)
    mqtt_thread.start()

    # Flask starten
    app.run(host='0.0.0.0', port=5000, debug=True)
