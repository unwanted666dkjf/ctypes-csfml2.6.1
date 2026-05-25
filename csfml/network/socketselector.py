import ctypes

from .types import (
	sfTcpSocket,
	sfUdpSocket,
	sfTcpListener,
	sfSocketSelector
)

from ..loader import Loader
from ..system.time import sfTime


Loader.NETWORK.sfSocketSelector_create.restype = ctypes.POINTER(sfSocketSelector)

def sfSocketSelector_create():	
	'''
	Args:
		void: None
	Returns:
		ctypes.POINTER(sfSocketSelector)
	'''
	return Loader.NETWORK.sfSocketSelector_create()


Loader.NETWORK.sfSocketSelector_copy.restype = ctypes.POINTER(sfSocketSelector)
Loader.NETWORK.sfSocketSelector_copy.argtypes = [ctypes.POINTER(sfSocketSelector)]

def sfSocketSelector_copy(selector):	
	'''
	Args:
		selector: ctypes.POINTER(sfSocketSelector)
	Returns:
		ctypes.POINTER(sfSocketSelector)
	'''
	return Loader.NETWORK.sfSocketSelector_copy(selector)


Loader.NETWORK.sfSocketSelector_destroy.restype = None
Loader.NETWORK.sfSocketSelector_destroy.argtypes = [ctypes.POINTER(sfSocketSelector)]

def sfSocketSelector_destroy(selector):	
	'''
	Args:
		selector: ctypes.POINTER(sfSocketSelector)
	Returns:
		None
	'''
	return Loader.NETWORK.sfSocketSelector_destroy(selector)


Loader.NETWORK.sfSocketSelector_addTcpListener.restype = None
Loader.NETWORK.sfSocketSelector_addTcpListener.argtypes = [ctypes.POINTER(sfSocketSelector), ctypes.POINTER(sfTcpListener)]

def sfSocketSelector_addTcpListener(selector, socket):	
	'''
	Args:
		selector: ctypes.POINTER(sfSocketSelector)
		socket: ctypes.POINTER(sfTcpListener)
	Returns:
		None
	'''
	return Loader.NETWORK.sfSocketSelector_addTcpListener(selector, socket)


Loader.NETWORK.sfSocketSelector_addTcpSocket.restype = None
Loader.NETWORK.sfSocketSelector_addTcpSocket.argtypes = [ctypes.POINTER(sfSocketSelector), ctypes.POINTER(sfTcpSocket)]

def sfSocketSelector_addTcpSocket(selector, socket):	
	'''
	Args:
		selector: ctypes.POINTER(sfSocketSelector)
		socket: ctypes.POINTER(sfTcpSocket)
	Returns:
		None
	'''
	return Loader.NETWORK.sfSocketSelector_addTcpSocket(selector, socket)


Loader.NETWORK.sfSocketSelector_addUdpSocket.restype = None
Loader.NETWORK.sfSocketSelector_addUdpSocket.argtypes = [ctypes.POINTER(sfSocketSelector), ctypes.POINTER(sfUdpSocket)]

def sfSocketSelector_addUdpSocket(selector, socket):	
	'''
	Args:
		selector: ctypes.POINTER(sfSocketSelector)
		socket: ctypes.POINTER(sfUdpSocket)
	Returns:
		None
	'''
	return Loader.NETWORK.sfSocketSelector_addUdpSocket(selector, socket)


Loader.NETWORK.sfSocketSelector_removeTcpListener.restype = None
Loader.NETWORK.sfSocketSelector_removeTcpListener.argtypes = [ctypes.POINTER(sfSocketSelector), ctypes.POINTER(sfTcpListener)]

def sfSocketSelector_removeTcpListener(selector, socket):	
	'''
	Args:
		selector: ctypes.POINTER(sfSocketSelector)
		socket: ctypes.POINTER(sfTcpListener)
	Returns:
		None
	'''
	return Loader.NETWORK.sfSocketSelector_removeTcpListener(selector, socket)


Loader.NETWORK.sfSocketSelector_removeTcpSocket.restype = None
Loader.NETWORK.sfSocketSelector_removeTcpSocket.argtypes = [ctypes.POINTER(sfSocketSelector), ctypes.POINTER(sfTcpSocket)]

def sfSocketSelector_removeTcpSocket(selector, socket):	
	'''
	Args:
		selector: ctypes.POINTER(sfSocketSelector)
		socket: ctypes.POINTER(sfTcpSocket)
	Returns:
		None
	'''
	return Loader.NETWORK.sfSocketSelector_removeTcpSocket(selector, socket)


Loader.NETWORK.sfSocketSelector_removeUdpSocket.restype = None
Loader.NETWORK.sfSocketSelector_removeUdpSocket.argtypes = [ctypes.POINTER(sfSocketSelector), ctypes.POINTER(sfUdpSocket)]

def sfSocketSelector_removeUdpSocket(selector, socket):	
	'''
	Args:
		selector: ctypes.POINTER(sfSocketSelector)
		socket: ctypes.POINTER(sfUdpSocket)
	Returns:
		None
	'''
	return Loader.NETWORK.sfSocketSelector_removeUdpSocket(selector, socket)


Loader.NETWORK.sfSocketSelector_clear.restype = None
Loader.NETWORK.sfSocketSelector_clear.argtypes = [ctypes.POINTER(sfSocketSelector)]

def sfSocketSelector_clear(selector):	
	'''
	Args:
		selector: ctypes.POINTER(sfSocketSelector)
	Returns:
		None
	'''
	return Loader.NETWORK.sfSocketSelector_clear(selector)


Loader.NETWORK.sfSocketSelector_wait.restype = ctypes.c_int
Loader.NETWORK.sfSocketSelector_wait.argtypes = [ctypes.POINTER(sfSocketSelector), sfTime]

def sfSocketSelector_wait(selector, timeout):	
	'''
	Args:
		selector: ctypes.POINTER(sfSocketSelector)
		timeout: sfTime
	Returns:
		ctypes.c_int
	'''
	return Loader.NETWORK.sfSocketSelector_wait(selector, timeout)


Loader.NETWORK.sfSocketSelector_isTcpListenerReady.restype = ctypes.c_int
Loader.NETWORK.sfSocketSelector_isTcpListenerReady.argtypes = [ctypes.POINTER(sfSocketSelector), ctypes.POINTER(sfTcpListener)]

def sfSocketSelector_isTcpListenerReady(selector, socket):	
	'''
	Args:
		selector: ctypes.POINTER(sfSocketSelector)
		socket: ctypes.POINTER(sfTcpListener)
	Returns:
		ctypes.c_int
	'''
	return Loader.NETWORK.sfSocketSelector_isTcpListenerReady(selector, socket)


Loader.NETWORK.sfSocketSelector_isTcpSocketReady.restype = ctypes.c_int
Loader.NETWORK.sfSocketSelector_isTcpSocketReady.argtypes = [ctypes.POINTER(sfSocketSelector), ctypes.POINTER(sfTcpSocket)]

def sfSocketSelector_isTcpSocketReady(selector, socket):	
	'''
	Args:
		selector: ctypes.POINTER(sfSocketSelector)
		socket: ctypes.POINTER(sfTcpSocket)
	Returns:
		ctypes.c_int
	'''
	return Loader.NETWORK.sfSocketSelector_isTcpSocketReady(selector, socket)


Loader.NETWORK.sfSocketSelector_isUdpSocketReady.restype = ctypes.c_int
Loader.NETWORK.sfSocketSelector_isUdpSocketReady.argtypes = [ctypes.POINTER(sfSocketSelector), ctypes.POINTER(sfUdpSocket)]

def sfSocketSelector_isUdpSocketReady(selector, socket):	
	'''
	Args:
		selector: ctypes.POINTER(sfSocketSelector)
		socket: ctypes.POINTER(sfUdpSocket)
	Returns:
		ctypes.c_int
	'''
	return Loader.NETWORK.sfSocketSelector_isUdpSocketReady(selector, socket)

