import ctypes


class sfVector3i(ctypes.Structure):
	_fields_ = [
		('x', ctypes.c_int),
		('y', ctypes.c_int),
		('z', ctypes.c_int),
	]


class sfVector3u(ctypes.Structure):
	_fields_ = [
		('x', ctypes.c_uint),
		('y', ctypes.c_uint),
		('z', ctypes.c_uint),
	]


class sfVector3f(ctypes.Structure):
	_fields_ = [
		('x', ctypes.c_float),
		('y', ctypes.c_float),
		('z', ctypes.c_float),
	]