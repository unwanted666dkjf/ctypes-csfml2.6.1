import ctypes


class sfVector2i(ctypes.Structure):
	_fields_ = [
		('x', ctypes.c_int),
		('y', ctypes.c_int),
	]


class sfVector2u(ctypes.Structure):
	_fields_ = [
		('x', ctypes.c_uint),
		('y', ctypes.c_uint),
	]


class sfVector2f(ctypes.Structure):
	_fields_ = [
		('x', ctypes.c_float),
		('y', ctypes.c_float),
	]