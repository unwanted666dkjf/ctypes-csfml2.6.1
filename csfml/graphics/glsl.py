import ctypes

from ..system.vector3 import sfVector3f
from ..system.vector2 import (
	sfVector2f,
	sfVector2i
)


sfGlslVec2 = sfVector2f


sfGlslIVec2 = sfVector2i


class sfGlslBvec2(ctypes.Structure):
	_fields_ = [
		('x', ctypes.c_int),
		('y', ctypes.c_int),
	]


class sfGlslIvec3(ctypes.Structure):
	_fields_ = [
		('x', ctypes.c_int),
		('y', ctypes.c_int),
		('z', ctypes.c_int),
	]


sfGlslVec3 = sfVector3f


class sfGlslBvec3(ctypes.Structure):
	_fields_ = [
		('x', ctypes.c_int),
		('y', ctypes.c_int),
		('z', ctypes.c_int),
	]


class sfGlslVec4(ctypes.Structure):
	_fields_ = [
		('x', ctypes.c_float),
		('y', ctypes.c_float),
		('z', ctypes.c_float),
		('w', ctypes.c_float),
	]


class sfGlslBvec4(ctypes.Structure):
	_fields_ = [
		('x', ctypes.c_int),
		('y', ctypes.c_int),
		('z', ctypes.c_int),
		('w', ctypes.c_int),
	]


class sfGlslMat3(ctypes.Structure):
	_fields_ = [
		('array', (ctypes.c_float * 9)),
	]


class sfGlslMat4(ctypes.Structure):
	_fields_ = [
		('array', (ctypes.c_float * 16)),
	]