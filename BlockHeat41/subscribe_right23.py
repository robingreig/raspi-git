#!/usr/bin/python3

import paho.mqtt.client as mqtt  #import the client1
import time
from queue import Queue
import os

q=Queue()
messages=[]
def on_connect(client, userdata, flags, rc):
    client1.connected_flag=True

def on_message(client1, userdata, message):
    m= str(message.payload.decode("utf-8"))
    q.put(m) #put messages on queue
    print("message received from def on_message  ",m)

def on_subscribe(client, userdata, mid, granted_qos):
    m="on_subscribe callback mid "+str(mid)

Q0S=1

broker_address="192.168.200.43"

client1 = mqtt.Client("P1")    #create new instance
client1.on_connect= on_connect        #attach function to callback
client1.on_message=on_message        #attach function to callback
#client1.on_publish =on_publish        #attach function to callback
client1.on_subscribe =on_subscribe        #attach function to callback
time.sleep(1)
print("connecting to broker")
client1.connected_flag=False
client1.connect(broker_address)      #connect to broker
print("starting the loop")
client1.loop_start()    #start the loop
print("subscribing QOS=",Q0S)

r=client1.subscribe("BlockHeat/right23",Q0S)
while not client1.connected_flag:
    print("waiting for connect")
    time.sleep(0.5)
while not q.empty():
    message = q.get()
    print("queue: ",message)
    if message == "false":
        print("message is false & turning ON right23")
        os.system("/home/robin/raspi-git/BlockHeat41/BH-right23-on-mqtt.py")
    if message == "true":
        print("message is true & turning OFF right23")
        os.system("/home/robin/raspi-git/BlockHeat41/BH-right23-off-mqtt.py")
client1.disconnect()
client1.loop_stop()
