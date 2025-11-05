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
    firstline = "POST /captchaLogin HTTP/1.1"+CRLF
    body='username=alice&password=SecretPassword123!'
    content_length='content-length: '+str(len(body))+CRLF
    con_type='Content-Type: application/x-www-form-urlencoded'+CRLF


    request = firstline + host + user_agent + con_type + content_length+CRLF +body

    print("request\n",request)


    client.send(request.encode())
    
    print("sent")
    httpresponse = client.recv(8192)
    response = httpresponse.decode()
    httpresponse = client.recv(8192)
    response = response + httpresponse.decode()
    print("received")
    challenge=response.split("close")[1].strip()
    print(challenge)
    try:
        number1= challenge[0:2]
        number1 = int(number1)
        challenge=challenge[2:]
    except:
        number1=challenge[0:1]
        number1 = int(number1)
        challenge=challenge[1:]

    try:
        number2= challenge[-2:]
        number2 = int(number2)
        challenge=challenge[:-2]
    except:
        number2=challenge[-1:0]
        number2 = int(number2)
        challenge=challenge[:-1]
    operator=challenge[-1:]

    print(number1,number2,operator)
    result=0
    match operator:
        case "+":
            result=number1+number2
        case "-":
            result=number1-number2
        case "*":
            result=number1*number2
    print(result)
    
    print("\nSECOND PACKET:")


    cookie = "Cookie: session="+response.split("Set-Cookie: session=")[1].split(';')[0] + CRLF
    print (cookie)
    print(response)
    client.close()


    client2=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    client2.connect((target_host,target_port))
    user_agent='User-Agent:CSEC-380'+CRLF
    host="Host:"+target_host+CRLF
    firstline = "POST /captchaValidate  HTTP/1.1" + CRLF
    solution = 'solution= '+str(result)+CRLF
    body=solution
    content_length='content-length: '+str(len(body))+CRLF
    con_type='Content-Type: application/x-www-form-urlencoded'+CRLF


    request2 = firstline + host + user_agent + con_type + cookie + content_length+CRLF +body

    print("request\n",request2)

    client2.send(request2.encode())
    httpresponse = client2.recv(8192)
    response = httpresponse.decode()
    httpresponse = client2.recv(8192)
    response2 = response + httpresponse.decode()

    print(response2)
    client2.close()


    client3=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    client3.connect((target_host,target_port))
    user_agent='User-Agent:CSEC-380'+CRLF
    host="Host:"+target_host+CRLF
    firstline = "POST /captchaSecurePage  HTTP/1.1" + CRLF
    solution = 'solution= '+str(result)+CRLF
    body=solution
    content_length='content-length: '+str(len(body))+CRLF
    con_type='Content-Type: application/x-www-form-urlencoded'+CRLF


    request3 = firstline + host + user_agent + con_type + cookie + content_length+CRLF +body

    print("request\n",request3)
    client3.send(request3.encode())
    httpresponse = client3.recv(8192)
    response = httpresponse.decode()
    httpresponse = client3.recv(8192)
    response3 = response + httpresponse.decode()

    print(response3)
    client3.close()

def main():
    calibrate()
if __name__=='__main__':
    main()