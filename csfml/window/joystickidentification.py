import ctypes


class sfJoystickIdentification(ctypes.Structure):
	_fields_ = [
		('name', ctypes.c_char_p),
		('vendorId', ctypes.c_uint),
		('productId', ctypes.c_uint),
	]