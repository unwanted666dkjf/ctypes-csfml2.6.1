import ctypes

from .rect import (
	sfIntRect,
	sfFloatRect
)


class sfGlyph(ctypes.Structure):
	_fields_ = [
		("advance", ctypes.c_float),
		("bounds", sfFloatRect),
		("textureRect", sfIntRect)
	]
