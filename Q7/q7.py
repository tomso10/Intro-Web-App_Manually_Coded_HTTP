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
    firstline = "POST /jsonLogin HTTP/1.1"+CRLF
    body='username=alice&password=SecretPassword123!'
    content_length='content-length: '+str(len(body))+CRLF
    con_type='Content-Type: application/x-www-form-urlencoded'+CRLF


    request = firstline + host + user_agent + con_type + content_length+CRLF +body
    print('request:\n',request)
    client.send(request.encode())
    
    print("sent")
    httpresponse = client.recv(8192)
    response = httpresponse.decode()
    httpresponse = client.recv(8192)
    response = response + httpresponse.decode()
    print("received")
    print(response)
    arr=response.split(" ")
    # json_code=arr[7]


    key=arr[len(arr)-1].split('"')[7]

    print("extract",key)


    print("\nSECOND PACKET:")


    cookie = "Cookie: session="+response.split("Set-Cookie: session=")[1].split(';')[0] + CRLF
    print ("cook",cookie)
    print(response)
    client.close()


    client2=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    client2.connect((target_host,target_port))
    user_agent='User-Agent:CSEC-380'+CRLF
    host="Host:"+target_host+CRLF
    firstline = "POST /jsonSecurePage HTTP/1.1" + CRLF

    body=f"apikey={key}"
    
    # body=''
    content_length='content-length: '+str(len(body))+CRLF
    con_type='Content-Type: application/x-www-form-urlencoded'+CRLF



    request2 = firstline + host + user_agent + con_type + cookie + content_length+CRLF +body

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