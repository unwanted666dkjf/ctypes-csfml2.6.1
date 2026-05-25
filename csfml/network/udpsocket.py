import ctypes

from .types import (
	sfPacket,
	sfUdpSocket
)
from .ipaddress import sfIpAddress

from ..loader import Loader


Loader.NETWORK.sfUdpSocket_create.restype = ctypes.POINTER(sfUdpSocket)

def sfUdpSocket_create():	
	'''
	Args:
		void: None
	Returns:
		ctypes.POINTER(sfUdpSocket)
	'''
	return Loader.NETWORK.sfUdpSocket_create()


Loader.NETWORK.sfUdpSocket_destroy.restype = None
Loader.NETWORK.sfUdpSocket_destroy.argtypes = [ctypes.POINTER(sfUdpSocket)]

def sfUdpSocket_destroy(socket):	
	'''
	Args:
		socket: ctypes.POINTER(sfUdpSocket)
	Returns:
		None
	'''
	return Loader.NETWORK.sfUdpSocket_destroy(socket)


Loader.NETWORK.sfUdpSocket_setBlocking.restype = None
Loader.NETWORK.sfUdpSocket_setBlocking.argtypes = [ctypes.POINTER(sfUdpSocket), ctypes.c_int]

def sfUdpSocket_setBlocking(socket, blocking):	
	'''
	Args:
		socket: ctypes.POINTER(sfUdpSocket)
		blocking: ctypes.c_int
	Returns:
		None
	'''
	return Loader.NETWORK.sfUdpSocket_setBlocking(socket, blocking)


Loader.NETWORK.sfUdpSocket_isBlocking.restype = ctypes.c_int
Loader.NETWORK.sfUdpSocket_isBlocking.argtypes = [ctypes.POINTER(sfUdpSocket)]

def sfUdpSocket_isBlocking(socket):	
	'''
	Args:
		socket: ctypes.POINTER(sfUdpSocket)
	Returns:
		ctypes.c_int
	'''
	return Loader.NETWORK.sfUdpSocket_isBlocking(socket)


Loader.NETWORK.sfUdpSocket_getLocalPort.restype = ctypes.c_ushort
Loader.NETWORK.sfUdpSocket_getLocalPort.argtypes = [ctypes.POINTER(sfUdpSocket)]

def sfUdpSocket_getLocalPort(socket):	
	'''
	Args:
		socket: ctypes.POINTER(sfUdpSocket)
	Returns:
		ctypes.c_ushort
	'''
	return Loader.NETWORK.sfUdpSocket_getLocalPort(socket)


Loader.NETWORK.sfUdpSocket_bind.restype = ctypes.c_int
Loader.NETWORK.sfUdpSocket_bind.argtypes = [ctypes.POINTER(sfUdpSocket), ctypes.c_ushort, sfIpAddress]

def sfUdpSocket_bind(socket, port, address):	
	'''
	Args:
		socket: ctypes.POINTER(sfUdpSocket)
		port: ctypes.c_ushort
		address: sfIpAddress
	Returns:
		ctypes.c_int
	'''
	return Loader.NETWORK.sfUdpSocket_bind(socket, port, address)


Loader.NETWORK.sfUdpSocket_unbind.restype = None
Loader.NETWORK.sfUdpSocket_unbind.argtypes = [ctypes.POINTER(sfUdpSocket)]

def sfUdpSocket_unbind(socket):	
	'''
	Args:
		socket: ctypes.POINTER(sfUdpSocket)
	Returns:
		None
	'''
	return Loader.NETWORK.sfUdpSocket_unbind(socket)


Loader.NETWORK.sfUdpSocket_send.restype = ctypes.c_int
Loader.NETWORK.sfUdpSocket_send.argtypes = [ctypes.POINTER(sfUdpSocket), ctypes.c_void_p, ctypes.c_ulonglong, sfIpAddress, ctypes.c_ushort]

def sfUdpSocket_send(socket, data, size, remoteAddress, remotePort):	
	'''
	Args:
		socket: ctypes.POINTER(sfUdpSocket)
		data: ctypes.c_void_p
		size: ctypes.c_ulonglong
		remoteAddress: sfIpAddress
		remotePort: ctypes.c_ushort
	Returns:
		ctypes.c_int
	'''
	return Loader.NETWORK.sfUdpSocket_send(socket, data, size, remoteAddress, remotePort)


Loader.NETWORK.sfUdpSocket_receive.restype = ctypes.c_int
Loader.NETWORK.sfUdpSocket_receive.argtypes = [ctypes.POINTER(sfUdpSocket), ctypes.c_void_p, ctypes.c_ulonglong, ctypes.POINTER(ctypes.c_ulonglong), ctypes.POINTER(sfIpAddress), ctypes.POINTER(ctypes.c_ushort)]

def sfUdpSocket_receive(socket, data, size, received, remoteAddress, remotePort):	
	'''
	Args:
		socket: ctypes.POINTER(sfUdpSocket)
		data: ctypes.c_void_p
		size: ctypes.c_ulonglong
		received: ctypes.POINTER(ctypes.c_ulonglong)
		remoteAddress: ctypes.POINTER(sfIpAddress)
		remotePort: ctypes.POINTER(ctypes.c_ushort)
	Returns:
		ctypes.c_int
	'''
	return Loader.NETWORK.sfUdpSocket_receive(socket, data, size, received, remoteAddress, remotePort)


Loader.NETWORK.sfUdpSocket_sendPacket.restype = ctypes.c_int
Loader.NETWORK.sfUdpSocket_sendPacket.argtypes = [ctypes.POINTER(sfUdpSocket), ctypes.POINTER(sfPacket), sfIpAddress, ctypes.c_ushort]

def sfUdpSocket_sendPacket(socket, packet, remoteAddress, remotePort):	
	'''
	Args:
		socket: ctypes.POINTER(sfUdpSocket)
		packet: ctypes.POINTER(sfPacket)
		remoteAddress: sfIpAddress
		remotePort: ctypes.c_ushort
	Returns:
		ctypes.c_int
	'''
	return Loader.NETWORK.sfUdpSocket_sendPacket(socket, packet, remoteAddress, remotePort)


Loader.NETWORK.sfUdpSocket_receivePacket.restype = ctypes.c_int
Loader.NETWORK.sfUdpSocket_receivePacket.argtypes = [ctypes.POINTER(sfUdpSocket), ctypes.POINTER(sfPacket), ctypes.POINTER(sfIpAddress), ctypes.POINTER(ctypes.c_ushort)]

def sfUdpSocket_receivePacket(socket, packet, remoteAddress, remotePort):	
	'''
	Args:
		socket: ctypes.POINTER(sfUdpSocket)
		packet: ctypes.POINTER(sfPacket)
		remoteAddress: ctypes.POINTER(sfIpAddress)
		remotePort: ctypes.POINTER(ctypes.c_ushort)
	Returns:
		ctypes.c_int
	'''
	return Loader.NETWORK.sfUdpSocket_receivePacket(socket, packet, remoteAddress, remotePort)


Loader.NETWORK.sfUdpSocket_maxDatagramSize.restype = ctypes.c_uint

def sfUdpSocket_maxDatagramSize():	
	'''
	Args:
		void: None
	Returns:
		ctypes.c_uint
	'''
	return Loader.NETWORK.sfUdpSocket_maxDatagramSize()

