import websockets
import simplejson as json
import time
import ssl
import streamlit as st
    
ws = websockets.WebSocket(sslopt={"cert_reqs": ssl.CERT_NONE})
ws.connect("wss://websockets.financialmodelingprep.com")
    
login = {
    'event':'login',
    'data': {
        'apiKey': "5ltyQmPv5Bf9f7ruqKuQXvGWIoct8BPx",
    }
}
    
subscribe = {
    'event':'subscribe',
    'data': {
        'ticker': "aapl",
    }
}

unsubscribe = {
    'event':'unsubscribe',
    'data': {
        'ticker': "aapl",
    }
}
    
ws.send(json.dumps(login))
     
time.sleep(1)
     
ws.send(json.dumps(subscribe))
     
time.sleep(1)
     
ws.send(json.dumps(unsubscribe))
    
while True:
    print(ws.recv())
