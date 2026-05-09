import json
import paho.mqtt.client as mqtt
import time

MQTT_BROKER = "ha.homebrain.dev"
MQTT_PORT = 1883


class DraginoPB1:
    def __init__(self, application_id, device_eui):
        self._device_eui = device_eui
        self._base_topic = f"application/{application_id}/device/{device_eui}/event/up"
        self._device = {
            "identifiers": [device_eui],
            "name": "Dragino Push Button PB1",
            "manufacturer": "Dragino",
            "model": "PB1"
        }

    def publish_config(self, client):
        # ---- Sensors ----

        # Temperature of the internal SHT41 sensor
        client.publish(f"homeassistant/sensor/{self._device_eui}/temperature/config", json.dumps({
            "name": "Temperature",
            "state_topic": self._base_topic,
            "value_template": "{{ value_json.object.TempC_SHT41 }}",
            "unit_of_measurement": "°C",
            "device_class": "temperature",
            "unique_id": f"{self._device_eui}_temperature",
            "device": self._device
        }), retain=True)

        # Humidity of the internal SHT41 sensor
        client.publish(f"homeassistant/sensor/{self._device_eui}/humidity/config", json.dumps({
            "name": "Humidity",
            "state_topic": self._base_topic,
            "value_template": "{{ value_json.object.Hum_SHT41 }}",
            "unit_of_measurement": "%",
            "device_class": "humidity",
            "unique_id": f"{self._device_eui}_humidity",
            "device": self._device
        }), retain=True)

        # Battery voltage
        client.publish(f"homeassistant/sensor/{self._device_eui}/battery/config", json.dumps({
            "name": "Battery",
            "state_topic": self._base_topic,
            "value_template": "{{ value_json.object.BatV }}",
            "unit_of_measurement": "V",
            "device_class": "voltage",
            "unique_id": f"{self._device_eui}_battery",
            "device": self._device
        }), retain=True)

        # RSSI of the last received uplink
        client.publish(f"homeassistant/sensor/{self._device_eui}/rssi/config", json.dumps({
            "name": "RSSI",
            "state_topic": self._base_topic,
            "value_template": "{{ value_json.rxInfo[0].rssi }}",
            "unit_of_measurement": "dBm",
            "device_class": "signal_strength",
            "unique_id": f"{self._device_eui}_rssi",
            "device": self._device
        }), retain=True)

        # Sound On Button Press
        client.publish(f"homeassistant/binary_sensor/{self._device_eui}/sound_on_press/config", json.dumps({
            "name": "Sound On Press",
            "state_topic": self._base_topic,
            "value_template": "{{ value_json.object.Sound_key }}",
            "payload_on": "OPEN",
            "payload_off": "CLOSED",
            #"device_class": "sound",
            "unique_id": f"{self._device_eui}_sound_on_press",
            "device": self._device  
        }), retain=True)

        # Sound On Button Ack
        client.publish(f"homeassistant/binary_sensor/{self._device_eui}/sound_on_ack/config", json.dumps({
            "name": "Sound On Ack",
            "state_topic": self._base_topic,
            "value_template": "{{ value_json.object.Sound_ACK }}",
            "payload_on": "OPEN",
            "payload_off": "CLOSED",
            #"device_class": "sound",
            "unique_id": f"{self._device_eui}_sound_on_ack",
            "device": self._device
         }), retain=True)

        # Reported button press (Alarm)
        client.publish(f"homeassistant/binary_sensor/{self._device_eui}/button_press/config", json.dumps({
            "name": "Button Pressed",
            "state_topic": self._base_topic,
            "value_template": "{{ value_json.object.Alarm }}",
            "payload_on": "TRUE",
            "payload_off": "FALSE",
            #"device_class": "occupancy",
            "unique_id": f"{self._device_eui}_button_press",
            "device": self._device
        }), retain=True)

        # ---- Device Trigger ----
        client.publish(f"homeassistant/device_automation/{self._device_eui}/button_press/config", json.dumps({
            "automation_type": "trigger",
            "topic": self._base_topic,
            "type": "button_short_press",
            "subtype": "button_1",
            "payload": "TRUE",
            "value_template": "{{ value_json.object.Alarm }}",
            "device": self._device
        }), retain=True)


class SentinumApollonQT:
    def __init__(self, application_id, device_eui):
        self._device_eui = device_eui
        self._base_topic = f"application/{application_id}/device/{device_eui}/event/up"
        self._device = {
            "identifiers": [device_eui],
            "name": "Sentinum Apollon-Q T",
            "manufacturer": "Sentinum",
            "model": "Apollon-Q T"
        }

    def publish_config(self, client):
        # Sensor example message directly from the device (from the official documentation):
        #tof_index:0
        #master_value:2837
        #product_version:5
        #internal_temperature:22
        #acc_open_cnt:0
        #tof_status:0
        #base_id:1
        #alarm:"ALARM"
        #up_cnt:6
        #minor_version:2
        #battery_voltage:3.5
        #acc_status:"OK"
        #acc_open:0
        #major_version:1
        #acc_impact:"OK"
        #tof_distance:2837
        #acc_orientation:0
        
        # Sensor for the master value measured by the ToF/Radar sensor
        client.publish(f"homeassistant/sensor/{self._device_eui}/master_value/config", json.dumps({
            "name": "Master Value",
            "state_topic": self._base_topic,
            "value_template": "{{ value_json.object.master_value }}",
            "unit_of_measurement": "mm",
            "device_class": "distance",
            "unique_id": f"{self._device_eui}_master_value",
            "device": self._device
        }), retain=True)

        # Sensor for the distance measured by the ToF sensor
        client.publish(f"homeassistant/sensor/{self._device_eui}/tof_distance/config", json.dumps({
            "name": "ToF Distance",
            "state_topic": self._base_topic,
            "value_template": "{{ value_json.object.tof_distance }}",
            "unit_of_measurement": "mm",
            "device_class": "distance",
            "unique_id": f"{self._device_eui}_tof_distance",
            "device": self._device
        }), retain=True)

        # Sensor for the internal temperature
        client.publish(f"homeassistant/sensor/{self._device_eui}/internal_temperature/config", json.dumps({
            "name": "Temperature",
            "state_topic": self._base_topic,
            "value_template": "{{ value_json.object.internal_temperature }}",
            "unit_of_measurement": "°C",
            "device_class": "temperature",
            "unique_id": f"{self._device_eui}_internal_temperature",
            "device": self._device
        }), retain=True)

class TTGOWatchS3:
    def __init__(self, application_id, device_eui):
        self._device_eui = device_eui
        self._base_topic = f"application/{application_id}/device/{device_eui}/event/up"
        self._device = {
            "identifiers": [device_eui],
            "name": "TTGO Watch S3",
            "manufacturer": "LilyGO",
            "model": "Watch S3"
        }

    def publish_config(self, client):
        # Sensor for the heart rate measured by the watch
        client.publish(f"homeassistant/sensor/{self._device_eui}/battery_voltage/config", json.dumps({
            "name": "Battery Voltage",
            "state_topic": self._base_topic,
            "value_template": "{{ value_json.object.battery_mv }}",
            "unit_of_measurement": "mV",
            "device_class": "voltage",
            "unique_id": f"{self._device_eui}_battery_voltage",
            "device": self._device
        }), retain=True)

                # ---- Device Trigger ----
        client.publish(f"homeassistant/device_automation/{self._device_eui}/button_press/config", json.dumps({
            "automation_type": "trigger",
            "topic": self._base_topic,
            "type": "button_short_press",
            "subtype": "button_1",
            "payload": "button_press",
            "value_template": "{{ value_json.object.event_type }}",
            "device": self._device
        }), retain=True)

client = mqtt.Client()
client.connect(MQTT_BROKER, MQTT_PORT, 60)

pb1 = DraginoPB1("7ea949e8-cf6f-4227-897b-02ddafbbbab4", "a84041194c5ef0e8")
pb1.publish_config(client)

apolonQT = SentinumApollonQT("7ea949e8-cf6f-4227-897b-02ddafbbbab4", "fca84a0100003533")
apolonQT.publish_config(client) 

ttgos3 = TTGOWatchS3("7ea949e8-cf6f-4227-897b-02ddafbbbab4", "64e833fffe77a3a0")
ttgos3.publish_config(client)

time.sleep(1)  # Give the MQTT client some time to publish the messages


client.disconnect()
