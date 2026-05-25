import ctypes

from .types import (
	sfTcpListener,
	sfTcpSocket
)
from .ipaddress import sfIpAddress

from ..loader import Loader


Loader.NETWORK.sfTcpListener_create.restype = ctypes.POINTER(sfTcpListener)

def sfTcpListener_create():	
	'''
	Args:
		void: None
	Returns:
		ctypes.POINTER(sfTcpListener)
	'''
	return Loader.NETWORK.sfTcpListener_create()


Loader.NETWORK.sfTcpListener_destroy.restype = None
Loader.NETWORK.sfTcpListener_destroy.argtypes = [ctypes.POINTER(sfTcpListener)]

def sfTcpListener_destroy(listener):	
	'''
	Args:
		listener: ctypes.POINTER(sfTcpListener)
	Returns:
		None
	'''
	return Loader.NETWORK.sfTcpListener_destroy(listener)


Loader.NETWORK.sfTcpListener_setBlocking.restype = None
Loader.NETWORK.sfTcpListener_setBlocking.argtypes = [ctypes.POINTER(sfTcpListener), ctypes.c_int]

def sfTcpListener_setBlocking(listener, blocking):	
	'''
	Args:
		listener: ctypes.POINTER(sfTcpListener)
		blocking: ctypes.c_int
	Returns:
		None
	'''
	return Loader.NETWORK.sfTcpListener_setBlocking(listener, blocking)


Loader.NETWORK.sfTcpListener_isBlocking.restype = ctypes.c_int
Loader.NETWORK.sfTcpListener_isBlocking.argtypes = [ctypes.POINTER(sfTcpListener)]

def sfTcpListener_isBlocking(listener):	
	'''
	Args:
		listener: ctypes.POINTER(sfTcpListener)
	Returns:
		ctypes.c_int
	'''
	return Loader.NETWORK.sfTcpListener_isBlocking(listener)


Loader.NETWORK.sfTcpListener_getLocalPort.restype = ctypes.c_ushort
Loader.NETWORK.sfTcpListener_getLocalPort.argtypes = [ctypes.POINTER(sfTcpListener)]

def sfTcpListener_getLocalPort(listener):	
	'''
	Args:
		listener: ctypes.POINTER(sfTcpListener)
	Returns:
		ctypes.c_ushort
	'''
	return Loader.NETWORK.sfTcpListener_getLocalPort(listener)


Loader.NETWORK.sfTcpListener_listen.restype = ctypes.c_int
Loader.NETWORK.sfTcpListener_listen.argtypes = [ctypes.POINTER(sfTcpListener), ctypes.c_ushort, sfIpAddress]

def sfTcpListener_listen(listener, port, address):	
	'''
	Args:
		listener: ctypes.POINTER(sfTcpListener)
		port: ctypes.c_ushort
		address: sfIpAddress
	Returns:
		ctypes.c_int
	'''
	return Loader.NETWORK.sfTcpListener_listen(listener, port, address)


Loader.NETWORK.sfTcpListener_accept.restype = ctypes.c_int
Loader.NETWORK.sfTcpListener_accept.argtypes = [ctypes.POINTER(sfTcpListener), ctypes.POINTER(ctypes.POINTER(sfTcpSocket))]

def sfTcpListener_accept(listener, connected):	
	'''
	Args:
		listener: ctypes.POINTER(sfTcpListener)
		connected: ctypes.POINTER(ctypes.POINTER(sfTcpSocket))
	Returns:
		ctypes.c_int
	'''
	return Loader.NETWORK.sfTcpListener_accept(listener, connected)
