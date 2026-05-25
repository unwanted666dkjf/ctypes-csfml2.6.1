import ctypes

from ..loader import Loader
from ..system.time import sfTime


class sfIpAddress(ctypes.Structure):
	_fields_ = [
		('address', (ctypes.c_char * 16)),
	]


Loader.NETWORK.sfIpAddress_fromString.restype = sfIpAddress
Loader.NETWORK.sfIpAddress_fromString.argtypes = [ctypes.c_char_p]

def sfIpAddress_fromString(address):	
	'''
	Args:
		address: ctypes.c_char_p
	Returns:
		sfIpAddress
	'''
	return Loader.NETWORK.sfIpAddress_fromString(address)


Loader.NETWORK.sfIpAddress_fromBytes.restype = sfIpAddress
Loader.NETWORK.sfIpAddress_fromBytes.argtypes = [ctypes.c_uint8, ctypes.c_uint8, ctypes.c_uint8, ctypes.c_uint8]

def sfIpAddress_fromBytes(char0, char1, char2, char3):	
	'''
	Args:
		char0: ctypes.c_uint8
		char1: ctypes.c_uint8
		char2: ctypes.c_uint8
		char3: ctypes.c_uint8
	Returns:
		sfIpAddress
	'''
	return Loader.NETWORK.sfIpAddress_fromBytes(char0, char1, char2, char3)


Loader.NETWORK.sfIpAddress_fromInteger.restype = sfIpAddress
Loader.NETWORK.sfIpAddress_fromInteger.argtypes = [ctypes.c_uint32]

def sfIpAddress_fromInteger(address):	
	'''
	Args:
		address: ctypes.c_uint32
	Returns:
		sfIpAddress
	'''
	return Loader.NETWORK.sfIpAddress_fromInteger(address)


Loader.NETWORK.sfIpAddress_toString.restype = None
Loader.NETWORK.sfIpAddress_toString.argtypes = [sfIpAddress, ctypes.c_char_p]

def sfIpAddress_toString(address, string):	
	'''
	Args:
		address: sfIpAddress
		string: ctypes.c_char_p
	Returns:
		None
	'''
	return Loader.NETWORK.sfIpAddress_toString(address, string)


Loader.NETWORK.sfIpAddress_toInteger.restype = ctypes.c_uint32
Loader.NETWORK.sfIpAddress_toInteger.argtypes = [sfIpAddress]

def sfIpAddress_toInteger(address):	
	'''
	Args:
		address: sfIpAddress
	Returns:
		ctypes.c_uint32
	'''
	return Loader.NETWORK.sfIpAddress_toInteger(address)


Loader.NETWORK.sfIpAddress_getLocalAddress.restype = sfIpAddress

def sfIpAddress_getLocalAddress():	
	'''
	Args:
		void: None
	Returns:
		sfIpAddress
	'''
	return Loader.NETWORK.sfIpAddress_getLocalAddress()


Loader.NETWORK.sfIpAddress_getPublicAddress.restype = sfIpAddress
Loader.NETWORK.sfIpAddress_getPublicAddress.argtypes = [sfTime]

def sfIpAddress_getPublicAddress(timeout):	
	'''
	Args:
		timeout: sfTime
	Returns:
		sfIpAddress
	'''
	return Loader.NETWORK.sfIpAddress_getPublicAddress(timeout)
