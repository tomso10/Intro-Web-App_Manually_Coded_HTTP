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
    firstline = "POST /delayedPostLogin HTTP/1.1"+CRLF
    body='username=alice&password=SecretPassword123!'
    content_length='content-length: '+str(len(body))+CRLF
    con_type='Content-Type: application/x-www-form-urlencoded'+CRLF


    request = firstline + host + user_agent + con_type + content_length+CRLF +body
    client.send(request.encode())
    print('request:\n',request)
    
    print("sent")
    httpresponse = client.recv(8192)
    response = httpresponse.decode()
    httpresponse = client.recv(8192)
    response = response + httpresponse.decode()
    print("received")
    print(response)



    print("\nSECOND PACKET:")
    time.sleep(30)

    cookie = "Cookie: session="+response.split("Set-Cookie: session=")[1].split(';')[0] + CRLF
    print (cookie)
    print(response)
    client.close()


    client2=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    client2.connect((target_host,target_port))
    user_agent='User-Agent:CSEC-380'+CRLF
    host="Host:"+target_host+CRLF
    firstline = "POST /delayedPostSecurePage HTTP/1.1" + CRLF
    body=''
    content_length='content-length: '+str(len(body))+CRLF
    con_type='Content-Type: application/x-www-form-urlencoded'+CRLF



    request2 = firstline + host + user_agent + cookie +body+content_length+con_type+ CRLF

    print('request:\n',request2)


    client2.send(request2.encode())
    httpresponse = client2.recv(8192)
    response = httpresponse.decode()
    httpresponse = client2.recv(8192)
    response2 = response + httpresponse.decode()

    print(response2)
    client2.close()
def main():
    calibrate()
if __name__=='__main__':
    main()