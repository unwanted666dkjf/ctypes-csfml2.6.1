import ctypes


class sfFontInfo(ctypes.Structure):
	_fields_ = [
		('family', ctypes.c_char_p),
	]