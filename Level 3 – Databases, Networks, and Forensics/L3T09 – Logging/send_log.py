import socket

message = "<12>You have been warned!"
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.sendto(message.encode(), ("127.0.0.1", 514))