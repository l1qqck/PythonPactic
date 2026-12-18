import json
import struct

def send_json(sock , data):
	body = json.dumps(data).encode("utf-8")
	header = struct.pack(">I", len(body))
	sock.sendall(header+ body)

def recv_json(sock):
	length = b""
	while len(length)<4:
		chunk = sock.recv(4 - len(length))
	
		if not chunk:
			return None
		length += chunk

	message_length = struct.unpack(">I", length)[0]

	body = b""
	while len(body) < message_length:
		chunk = sock.recv(message_length - len(body))
		
		if not chunk:
			return None
		body+= chunk

	return json.loads(body.decode("utf-8"))