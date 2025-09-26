from gpiozero import Button
import paho.mqtt.client as mqtt
import time


button = Button(2)


def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("Connected to broker")
        global Connected  # Use global variable
        Connected = True  # Signal connection

    else:
        print("Connection failed")

Connected = False  # global variable for the state of the connection

client = mqtt.Client()
client.on_connect = on_connect
client.connect("197.255.72.230", 1883, 60)
client.loop_start()  # start the loop

while Connected != True:  # Wait for connection
    time.sleep(0.1)
flag = True
def send_on():
    if flag == True:
        client.publish("glblcd/josh&john", 'on')
        flag = False
    else:
        client.publish("glblcd/josh&john", 'off')
        flag = True


button.when_pressed = send_on


try:
    while True:
        time.sleep(0.1)


except KeyboardInterrupt:
    client.disconnect()
    client.loop_stop()