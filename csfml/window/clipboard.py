import ctypes

from ..loader import Loader


Loader.WINDOW.sfClipboard_getString.restype = ctypes.c_char_p

def sfClipboard_getString():	
	'''
	Args:
		void: None
	Returns:
		ctypes.c_char_p
	'''
	return Loader.WINDOW.sfClipboard_getString()


Loader.WINDOW.sfClipboard_getUnicodeString.restype = ctypes.POINTER(ctypes.c_uint32)

def sfClipboard_getUnicodeString():	
	'''
	Args:
		void: None
	Returns:
		ctypes.POINTER(ctypes.c_uint32)
	'''
	return Loader.WINDOW.sfClipboard_getUnicodeString()


Loader.WINDOW.sfClipboard_setString.restype = None
Loader.WINDOW.sfClipboard_setString.argtypes = [ctypes.c_char_p]

def sfClipboard_setString(text):	
	'''
	Args:
		text: ctypes.c_char_p
	Returns:
		None
	'''
	return Loader.WINDOW.sfClipboard_setString(text)


Loader.WINDOW.sfClipboard_setUnicodeString.restype = None
Loader.WINDOW.sfClipboard_setUnicodeString.argtypes = [ctypes.POINTER(ctypes.c_uint32)]

def sfClipboard_setUnicodeString(text):	
	'''
	Args:
		text: ctypes.POINTER(ctypes.c_uint32)
	Returns:
		None
	'''
	return Loader.WINDOW.sfClipboard_setUnicodeString(text)

