import ctypes

from .types import sfPacket

from ..loader import Loader


Loader.NETWORK.sfPacket_create.restype = ctypes.POINTER(sfPacket)

def sfPacket_create():	
	'''
	Args:
		void: None
	Returns:
		ctypes.POINTER(sfPacket)
	'''
	return Loader.NETWORK.sfPacket_create()


Loader.NETWORK.sfPacket_copy.restype = ctypes.POINTER(sfPacket)
Loader.NETWORK.sfPacket_copy.argtypes = [ctypes.POINTER(sfPacket)]

def sfPacket_copy(packet):	
	'''
	Args:
		packet: ctypes.POINTER(sfPacket)
	Returns:
		ctypes.POINTER(sfPacket)
	'''
	return Loader.NETWORK.sfPacket_copy(packet)


Loader.NETWORK.sfPacket_destroy.restype = None
Loader.NETWORK.sfPacket_destroy.argtypes = [ctypes.POINTER(sfPacket)]

def sfPacket_destroy(packet):	
	'''
	Args:
		packet: ctypes.POINTER(sfPacket)
	Returns:
		None
	'''
	return Loader.NETWORK.sfPacket_destroy(packet)


Loader.NETWORK.sfPacket_append.restype = None
Loader.NETWORK.sfPacket_append.argtypes = [ctypes.POINTER(sfPacket), ctypes.c_void_p, ctypes.c_ulonglong]

def sfPacket_append(packet, data, sizeInBytes):	
	'''
	Args:
		packet: ctypes.POINTER(sfPacket)
		data: ctypes.c_void_p
		sizeInBytes: ctypes.c_ulonglong
	Returns:
		None
	'''
	return Loader.NETWORK.sfPacket_append(packet, data, sizeInBytes)


Loader.NETWORK.sfPacket_getReadPosition.restype = ctypes.c_ulonglong
Loader.NETWORK.sfPacket_getReadPosition.argtypes = [ctypes.POINTER(sfPacket)]

def sfPacket_getReadPosition(packet):	
	'''
	Args:
		packet: ctypes.POINTER(sfPacket)
	Returns:
		ctypes.c_ulonglong
	'''
	return Loader.NETWORK.sfPacket_getReadPosition(packet)


Loader.NETWORK.sfPacket_clear.restype = None
Loader.NETWORK.sfPacket_clear.argtypes = [ctypes.POINTER(sfPacket)]

def sfPacket_clear(packet):	
	'''
	Args:
		packet: ctypes.POINTER(sfPacket)
	Returns:
		None
	'''
	return Loader.NETWORK.sfPacket_clear(packet)


Loader.NETWORK.sfPacket_getData.restype = ctypes.c_void_p
Loader.NETWORK.sfPacket_getData.argtypes = [ctypes.POINTER(sfPacket)]

def sfPacket_getData(packet):	
	'''
	Args:
		packet: ctypes.POINTER(sfPacket)
	Returns:
		ctypes.c_void_p
	'''
	return Loader.NETWORK.sfPacket_getData(packet)


Loader.NETWORK.sfPacket_getDataSize.restype = ctypes.c_ulonglong
Loader.NETWORK.sfPacket_getDataSize.argtypes = [ctypes.POINTER(sfPacket)]

def sfPacket_getDataSize(packet):	
	'''
	Args:
		packet: ctypes.POINTER(sfPacket)
	Returns:
		ctypes.c_ulonglong
	'''
	return Loader.NETWORK.sfPacket_getDataSize(packet)


Loader.NETWORK.sfPacket_endOfPacket.restype = ctypes.c_int
Loader.NETWORK.sfPacket_endOfPacket.argtypes = [ctypes.POINTER(sfPacket)]

def sfPacket_endOfPacket(packet):	
	'''
	Args:
		packet: ctypes.POINTER(sfPacket)
	Returns:
		ctypes.c_int
	'''
	return Loader.NETWORK.sfPacket_endOfPacket(packet)


Loader.NETWORK.sfPacket_canRead.restype = ctypes.c_int
Loader.NETWORK.sfPacket_canRead.argtypes = [ctypes.POINTER(sfPacket)]

def sfPacket_canRead(packet):	
	'''
	Args:
		packet: ctypes.POINTER(sfPacket)
	Returns:
		ctypes.c_int
	'''
	return Loader.NETWORK.sfPacket_canRead(packet)


Loader.NETWORK.sfPacket_readBool.restype = ctypes.c_int
Loader.NETWORK.sfPacket_readBool.argtypes = [ctypes.POINTER(sfPacket)]

def sfPacket_readBool(packet):	
	'''
	Args:
		packet: ctypes.POINTER(sfPacket)
	Returns:
		ctypes.c_int
	'''
	return Loader.NETWORK.sfPacket_readBool(packet)


Loader.NETWORK.sfPacket_readInt8.restype = ctypes.c_int8
Loader.NETWORK.sfPacket_readInt8.argtypes = [ctypes.POINTER(sfPacket)]

def sfPacket_readInt8(packet):	
	'''
	Args:
		packet: ctypes.POINTER(sfPacket)
	Returns:
		ctypes.c_int8
	'''
	return Loader.NETWORK.sfPacket_readInt8(packet)


Loader.NETWORK.sfPacket_readUint8.restype = ctypes.c_uint8
Loader.NETWORK.sfPacket_readUint8.argtypes = [ctypes.POINTER(sfPacket)]

def sfPacket_readUint8(packet):	
	'''
	Args:
		packet: ctypes.POINTER(sfPacket)
	Returns:
		ctypes.c_uint8
	'''
	return Loader.NETWORK.sfPacket_readUint8(packet)


Loader.NETWORK.sfPacket_readInt16.restype = ctypes.c_int16
Loader.NETWORK.sfPacket_readInt16.argtypes = [ctypes.POINTER(sfPacket)]

def sfPacket_readInt16(packet):	
	'''
	Args:
		packet: ctypes.POINTER(sfPacket)
	Returns:
		ctypes.c_int16
	'''
	return Loader.NETWORK.sfPacket_readInt16(packet)


Loader.NETWORK.sfPacket_readUint16.restype = ctypes.c_uint16
Loader.NETWORK.sfPacket_readUint16.argtypes = [ctypes.POINTER(sfPacket)]

def sfPacket_readUint16(packet):	
	'''
	Args:
		packet: ctypes.POINTER(sfPacket)
	Returns:
		ctypes.c_uint16
	'''
	return Loader.NETWORK.sfPacket_readUint16(packet)


Loader.NETWORK.sfPacket_readInt32.restype = ctypes.c_int32
Loader.NETWORK.sfPacket_readInt32.argtypes = [ctypes.POINTER(sfPacket)]

def sfPacket_readInt32(packet):	
	'''
	Args:
		packet: ctypes.POINTER(sfPacket)
	Returns:
		ctypes.c_int32
	'''
	return Loader.NETWORK.sfPacket_readInt32(packet)


Loader.NETWORK.sfPacket_readUint32.restype = ctypes.c_uint32
Loader.NETWORK.sfPacket_readUint32.argtypes = [ctypes.POINTER(sfPacket)]

def sfPacket_readUint32(packet):	
	'''
	Args:
		packet: ctypes.POINTER(sfPacket)
	Returns:
		ctypes.c_uint32
	'''
	return Loader.NETWORK.sfPacket_readUint32(packet)


Loader.NETWORK.sfPacket_readFloat.restype = ctypes.c_float
Loader.NETWORK.sfPacket_readFloat.argtypes = [ctypes.POINTER(sfPacket)]

def sfPacket_readFloat(packet):	
	'''
	Args:
		packet: ctypes.POINTER(sfPacket)
	Returns:
		ctypes.c_float
	'''
	return Loader.NETWORK.sfPacket_readFloat(packet)


Loader.NETWORK.sfPacket_readDouble.restype = ctypes.c_double
Loader.NETWORK.sfPacket_readDouble.argtypes = [ctypes.POINTER(sfPacket)]

def sfPacket_readDouble(packet):	
	'''
	Args:
		packet: ctypes.POINTER(sfPacket)
	Returns:
		ctypes.c_double
	'''
	return Loader.NETWORK.sfPacket_readDouble(packet)


Loader.NETWORK.sfPacket_readString.restype = None
Loader.NETWORK.sfPacket_readString.argtypes = [ctypes.POINTER(sfPacket), ctypes.c_char_p]

def sfPacket_readString(packet, string):	
	'''
	Args:
		packet: ctypes.POINTER(sfPacket)
		string: ctypes.c_char_p
	Returns:
		None
	'''
	return Loader.NETWORK.sfPacket_readString(packet, string)


Loader.NETWORK.sfPacket_readWideString.restype = None
Loader.NETWORK.sfPacket_readWideString.argtypes = [ctypes.POINTER(sfPacket), ctypes.c_wchar_p]

def sfPacket_readWideString(packet, string):	
	'''
	Args:
		packet: ctypes.POINTER(sfPacket)
		string: ctypes.c_wchar_p
	Returns:
		None
	'''
	return Loader.NETWORK.sfPacket_readWideString(packet, string)


Loader.NETWORK.sfPacket_writeBool.restype = None
Loader.NETWORK.sfPacket_writeBool.argtypes = [ctypes.POINTER(sfPacket), ctypes.c_int]

def sfPacket_writeBool(packet, v):	
	'''
	Args:
		packet: ctypes.POINTER(sfPacket)
		v: ctypes.c_int
	Returns:
		None
	'''
	return Loader.NETWORK.sfPacket_writeBool(packet, v)


Loader.NETWORK.sfPacket_writeInt8.restype = None
Loader.NETWORK.sfPacket_writeInt8.argtypes = [ctypes.POINTER(sfPacket), ctypes.c_int8]

def sfPacket_writeInt8(packet, __int8):	
	'''
	Args:
		packet: ctypes.POINTER(sfPacket)
		__int8: ctypes.c_int8
	Returns:
		None
	'''
	return Loader.NETWORK.sfPacket_writeInt8(packet, __int8)


Loader.NETWORK.sfPacket_writeUint8.restype = None
Loader.NETWORK.sfPacket_writeUint8.argtypes = [ctypes.POINTER(sfPacket), ctypes.c_uint8]

def sfPacket_writeUint8(packet, u__int8):	
	'''
	Args:
		packet: ctypes.POINTER(sfPacket)
		u__int8: ctypes.c_uint8
	Returns:
		None
	'''
	return Loader.NETWORK.sfPacket_writeUint8(packet, u__int8)


Loader.NETWORK.sfPacket_writeInt16.restype = None
Loader.NETWORK.sfPacket_writeInt16.argtypes = [ctypes.POINTER(sfPacket), ctypes.c_int16]

def sfPacket_writeInt16(packet, __int16):	
	'''
	Args:
		packet: ctypes.POINTER(sfPacket)
		__int16: ctypes.c_int16
	Returns:
		None
	'''
	return Loader.NETWORK.sfPacket_writeInt16(packet, ctypes.c_int16)


Loader.NETWORK.sfPacket_writeUint16.restype = None
Loader.NETWORK.sfPacket_writeUint16.argtypes = [ctypes.POINTER(sfPacket), ctypes.c_uint16]

def sfPacket_writeUint16(packet, u__int16):	
	'''
	Args:
		packet: ctypes.POINTER(sfPacket)
		u__int16: ctypes.c_int16
	Returns:
		None
	'''
	return Loader.NETWORK.sfPacket_writeUint16(packet, u__int16)


Loader.NETWORK.sfPacket_writeInt32.restype = None
Loader.NETWORK.sfPacket_writeInt32.argtypes = [ctypes.POINTER(sfPacket), ctypes.c_int32]

def sfPacket_writeInt32(packet, __int32):	
	'''
	Args:
		packet: ctypes.POINTER(sfPacket)
		__int32: ctypes.c_int32
	Returns:
		None
	'''
	return Loader.NETWORK.sfPacket_writeInt32(packet, __int32)


Loader.NETWORK.sfPacket_writeUint32.restype = None
Loader.NETWORK.sfPacket_writeUint32.argtypes = [ctypes.POINTER(sfPacket), ctypes.c_uint32]

def sfPacket_writeUint32(packet, u__int32):	
	'''
	Args:
		packet: ctypes.POINTER(sfPacket)
		u__int32: ctypes.c_int32
	Returns:
		None
	'''
	return Loader.NETWORK.sfPacket_writeUint32(packet, u__int32)


Loader.NETWORK.sfPacket_writeFloat.restype = None
Loader.NETWORK.sfPacket_writeFloat.argtypes = [ctypes.POINTER(sfPacket), ctypes.c_float]

def sfPacket_writeFloat(packet, float_):	
	'''
	Args:
		packet: ctypes.POINTER(sfPacket)
		float_: ctypes.c_float
	Returns:
		None
	'''
	return Loader.NETWORK.sfPacket_writeFloat(packet, float_)


Loader.NETWORK.sfPacket_writeDouble.restype = None
Loader.NETWORK.sfPacket_writeDouble.argtypes = [ctypes.POINTER(sfPacket), ctypes.c_double]

def sfPacket_writeDouble(packet, double):	
	'''
	Args:
		packet: ctypes.POINTER(sfPacket)
		double: ctypes.c_double
	Returns:
		None
	'''
	return Loader.NETWORK.sfPacket_writeDouble(packet, double)


Loader.NETWORK.sfPacket_writeString.restype = None
Loader.NETWORK.sfPacket_writeString.argtypes = [ctypes.POINTER(sfPacket), ctypes.c_char_p]

def sfPacket_writeString(packet, string):	
	'''
	Args:
		packet: ctypes.POINTER(sfPacket)
		string: ctypes.c_char_p
	Returns:
		None
	'''
	return Loader.NETWORK.sfPacket_writeString(packet, string)


Loader.NETWORK.sfPacket_writeWideString.restype = None
Loader.NETWORK.sfPacket_writeWideString.argtypes = [ctypes.POINTER(sfPacket), ctypes.c_wchar_p]

def sfPacket_writeWideString(packet, string):	
	'''
	Args:
		packet: ctypes.POINTER(sfPacket)
		string: ctypes.c_wchar_p
	Returns:
		None
	'''
	return Loader.NETWORK.sfPacket_writeWideString(packet, string)
