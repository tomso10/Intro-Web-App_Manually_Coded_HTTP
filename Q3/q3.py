import socket
import time
import json
target_host='hw3.csec380.fun'
target_port=380
CRLF='\r\n'

def calibrate():
    client=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    client.connect((target_host,target_port))
    user_agent='User-Agent:CSEC-380\r\n'
    host="Host:"+target_host+"\r\n"
    auth_header='Authorization:'+'Basic YWxpY2U6U2VjcmV0UGFzc3dvcmQxMjMh'+'\r\n'
    firstline = "GET /basic HTTP/1.1" + CRLF
    request = firstline + host + user_agent + auth_header  + CRLF
    client.send(request.encode())
    print('request:\n',request)


    httpresponse = client.recv(8192)
    response = httpresponse.decode()
    httpresponse = client.recv(8192)
    response = response + httpresponse.decode()
    client.close()
    print(response)

def main():
    calibrate()
if __name__=='__main__':
    main()