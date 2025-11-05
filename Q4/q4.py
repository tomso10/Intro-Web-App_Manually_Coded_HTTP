import socket
import time
import json
target_host='hw3.csec380.fun'
target_port=380
CRLF='\r\n'

def calibrate():

    client=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    client.connect((target_host,target_port))
    user_agent='User-Agent:CSEC-380'+CRLF
    host="Host:"+target_host+CRLF
    firstline = "GET /getLogin?username=alice&password=SecretPassword123! HTTP/1.1" + CRLF
    request = firstline + host + user_agent  + CRLF

    client.send(request.encode())
    httpresponse = client.recv(8192)
    response = httpresponse.decode()
    httpresponse = client.recv(8192)
    response = response + httpresponse.decode()
    print('request:\n',request)

    print(response)

    print("\nSECOND PACKET:")
    
    # firstline2 = "GET /getSecurePage HTTP/1.1" + CRLF
    # close="Connection: close"
    cookie = "Cookie: session="+response.split("Set-Cookie: session=")[1].split(';')[0] + CRLF
    print (cookie)
    # request2 = firstline2 + host + user_agent + cookie + CRLF
    # client.send(request2.encode())
    # httpresponse = client.recv(8192)
    # response = httpresponse.decode()
    
    
    print(response)
    client.close()


    client2=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    client2.connect((target_host,target_port))
    user_agent='User-Agent:CSEC-380'+CRLF
    host="Host:"+target_host+CRLF
    firstline = "GET /getSecurePage HTTP/1.1" + CRLF
    request2 = firstline + host + user_agent + cookie + CRLF
    client2.send(request2.encode())
    httpresponse = client2.recv(8192)
    response = httpresponse.decode()
    httpresponse = client2.recv(8192)
    response2 = response + httpresponse.decode()
    print('request:\n',request2)


    print(response2)
    client2.close()
def main():
    calibrate()
if __name__=='__main__':
    main()