import socket 
import threading
import time

print ('Scanner Mad_Ice  NetWork info ')
rede = 'scanme.nmap.org'

servicos = {
21:'FTP',
22:'SSH',
25:'SMTP',
53:'DNS',
80:'HTTP',
110:'POP3',
143:'IMAP',
443:'HTTPS'
}

def conectar(porta):
    net=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    net.settimeout(0.5)
    try :
        net.connect((rede,porta))
        if porta in servicos:
            print("Porta aberta:",porta,"->",servicos[porta])
        else:
            print("Porta aberta",porta,"servicos desconhecidos")
    except:
        pass
    net.close()
    Thread=[]
for porta in range(1,500):
    t = threading.Thread(target=conectar,args=(porta,))
    t.start()
    time.sleep(0.01)
    
print('scaniei')