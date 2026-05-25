import ctypes

from .types import (
	sfPacket,
	sfTcpSocket
)
from .ipaddress import sfIpAddress

from ..loader import Loader
from ..system.time import sfTime


Loader.NETWORK.sfTcpSocket_create.restype = ctypes.POINTER(sfTcpSocket)

def sfTcpSocket_create():	
	'''
	Args:
		void: None
	Returns:
		ctypes.POINTER(sfTcpSocket)
	'''
	return Loader.NETWORK.sfTcpSocket_create()


Loader.NETWORK.sfTcpSocket_destroy.restype = None
Loader.NETWORK.sfTcpSocket_destroy.argtypes = [ctypes.POINTER(sfTcpSocket)]

def sfTcpSocket_destroy(socket):	
	'''
	Args:
		socket: ctypes.POINTER(sfTcpSocket)
	Returns:
		None
	'''
	return Loader.NETWORK.sfTcpSocket_destroy(socket)


Loader.NETWORK.sfTcpSocket_setBlocking.restype = None
Loader.NETWORK.sfTcpSocket_setBlocking.argtypes = [ctypes.POINTER(sfTcpSocket), ctypes.c_int]

def sfTcpSocket_setBlocking(socket, blocking):	
	'''
	Args:
		socket: ctypes.POINTER(sfTcpSocket)
		blocking: ctypes.c_int
	Returns:
		None
	'''
	return Loader.NETWORK.sfTcpSocket_setBlocking(socket, blocking)


Loader.NETWORK.sfTcpSocket_isBlocking.restype = ctypes.c_int
Loader.NETWORK.sfTcpSocket_isBlocking.argtypes = [ctypes.POINTER(sfTcpSocket)]

def sfTcpSocket_isBlocking(socket):	
	'''
	Args:
		socket: ctypes.POINTER(sfTcpSocket)
	Returns:
		ctypes.c_int
	'''
	return Loader.NETWORK.sfTcpSocket_isBlocking(socket)


Loader.NETWORK.sfTcpSocket_getLocalPort.restype = ctypes.c_ushort
Loader.NETWORK.sfTcpSocket_getLocalPort.argtypes = [ctypes.POINTER(sfTcpSocket)]

def sfTcpSocket_getLocalPort(socket):	
	'''
	Args:
		socket: ctypes.POINTER(sfTcpSocket)
	Returns:
		ctypes.c_ushort
	'''
	return Loader.NETWORK.sfTcpSocket_getLocalPort(socket)


Loader.NETWORK.sfTcpSocket_getRemoteAddress.restype = sfIpAddress
Loader.NETWORK.sfTcpSocket_getRemoteAddress.argtypes = [ctypes.POINTER(sfTcpSocket)]

def sfTcpSocket_getRemoteAddress(socket):	
	'''
	Args:
		socket: ctypes.POINTER(sfTcpSocket)
	Returns:
		sfIpAddress
	'''
	return Loader.NETWORK.sfTcpSocket_getRemoteAddress(socket)


Loader.NETWORK.sfTcpSocket_getRemotePort.restype = ctypes.c_ushort
Loader.NETWORK.sfTcpSocket_getRemotePort.argtypes = [ctypes.POINTER(sfTcpSocket)]

def sfTcpSocket_getRemotePort(socket):	
	'''
	Args:
		socket: ctypes.POINTER(sfTcpSocket)
	Returns:
		ctypes.c_ushort
	'''
	return Loader.NETWORK.sfTcpSocket_getRemotePort(socket)


Loader.NETWORK.sfTcpSocket_connect.restype = ctypes.c_int
Loader.NETWORK.sfTcpSocket_connect.argtypes = [ctypes.POINTER(sfTcpSocket), sfIpAddress, ctypes.c_ushort, sfTime]

def sfTcpSocket_connect(socket, remoteAddress, remotePort, timeout):	
	'''
	Args:
		socket: ctypes.POINTER(sfTcpSocket)
		remoteAddress: sfIpAddress
		remotePort: ctypes.c_ushort
		timeout: sfTime
	Returns:
		ctypes.c_int
	'''
	return Loader.NETWORK.sfTcpSocket_connect(socket, remoteAddress, remotePort, timeout)


Loader.NETWORK.sfTcpSocket_disconnect.restype = None
Loader.NETWORK.sfTcpSocket_disconnect.argtypes = [ctypes.POINTER(sfTcpSocket)]

def sfTcpSocket_disconnect(socket):	
	'''
	Args:
		socket: ctypes.POINTER(sfTcpSocket)
	Returns:
		None
	'''
	return Loader.NETWORK.sfTcpSocket_disconnect(socket)


Loader.NETWORK.sfTcpSocket_send.restype = ctypes.c_int
Loader.NETWORK.sfTcpSocket_send.argtypes = [ctypes.POINTER(sfTcpSocket), ctypes.c_void_p, ctypes.c_ulonglong]

def sfTcpSocket_send(socket, data, size):	
	'''
	Args:
		socket: ctypes.POINTER(sfTcpSocket)
		data: ctypes.c_void_p
		size: ctypes.c_ulonglong
	Returns:
		ctypes.c_int
	'''
	return Loader.NETWORK.sfTcpSocket_send(socket, data, size)


Loader.NETWORK.sfTcpSocket_sendPartial.restype = ctypes.c_int
Loader.NETWORK.sfTcpSocket_sendPartial.argtypes = [ctypes.POINTER(sfTcpSocket), ctypes.c_void_p, ctypes.c_ulonglong, ctypes.POINTER(ctypes.c_ulonglong)]

def sfTcpSocket_sendPartial(socket, data, size, sent):	
	'''
	Args:
		socket: ctypes.POINTER(sfTcpSocket)
		data: ctypes.c_void_p
		size: ctypes.c_ulonglong
		sent: ctypes.POINTER(ctypes.c_ulonglong)
	Returns:
		ctypes.c_int
	'''
	return Loader.NETWORK.sfTcpSocket_sendPartial(socket, data, size, sent)


Loader.NETWORK.sfTcpSocket_receive.restype = ctypes.c_int
Loader.NETWORK.sfTcpSocket_receive.argtypes = [ctypes.POINTER(sfTcpSocket), ctypes.c_void_p, ctypes.c_ulonglong, ctypes.POINTER(ctypes.c_ulonglong)]

def sfTcpSocket_receive(socket, data, size, received):	
	'''
	Args:
		socket: ctypes.POINTER(sfTcpSocket)
		data: ctypes.c_void_p
		size: ctypes.c_ulonglong
		received: ctypes.POINTER(ctypes.c_ulonglong)
	Returns:
		ctypes.c_int
	'''
	return Loader.NETWORK.sfTcpSocket_receive(socket, data, size, received)


Loader.NETWORK.sfTcpSocket_sendPacket.restype = ctypes.c_int
Loader.NETWORK.sfTcpSocket_sendPacket.argtypes = [ctypes.POINTER(sfTcpSocket), ctypes.POINTER(sfPacket)]

def sfTcpSocket_sendPacket(socket, packet):	
	'''
	Args:
		socket: ctypes.POINTER(sfTcpSocket)
		packet: ctypes.POINTER(sfPacket)
	Returns:
		ctypes.c_int
	'''
	return Loader.NETWORK.sfTcpSocket_sendPacket(socket, packet)


Loader.NETWORK.sfTcpSocket_receivePacket.restype = ctypes.c_int
Loader.NETWORK.sfTcpSocket_receivePacket.argtypes = [ctypes.POINTER(sfTcpSocket), ctypes.POINTER(sfPacket)]

def sfTcpSocket_receivePacket(socket, packet):	
	'''
	Args:
		socket: ctypes.POINTER(sfTcpSocket)
		packet: ctypes.POINTER(sfPacket)
	Returns:
		ctypes.c_int
	'''
	return Loader.NETWORK.sfTcpSocket_receivePacket(socket, packet)
