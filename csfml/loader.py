import os
import sys
import ctypes


CODING = 'utf-8'

PLATFORM = sys.platform

TARGET_DLLS = 'csfml-system-2', 'csfml-window-2', 'csfml-graphics-2', 'csfml-audio-2', 'csfml-network-2'


def get_so_ext():
	if PLATFORM == 'win32':
		return 'dll'
	else:
		return 'so'


def format_path(path):
	p = (
		''.join(c for c in path if c not in '\r\n\t\'\"')
		.replace('\\', '/')
		.replace('//', '/')
		.strip()
	)
	if p.endswith('/'):
		return p[:-1]
	return p


class Loader:
	
	GRAPHICS = None
	
	NETWORK = None
	
	WINDOW = None
	
	SYSTEM = None
	
	AUDIO = None
	
	LOADED = False
	
	
	@staticmethod
	def load(bin_folder):
		# With python27 make sure path to shared libs in PATH variable
		if Loader.LOADED:
			sys.stdout.write('Shared libs already loaded!\n')
			return
		bins_folder = format_path(bin_folder)
		if not os.path.isdir(bins_folder):
			sys.stdout.write('%s doesn\'t exists or not a directory!\n' % bins_folder)
			return
		Loader.SYSTEM, Loader.WINDOW, Loader.GRAPHICS, Loader.AUDIO, Loader.NETWORK = (
			ctypes.CDLL(format_path('%s/%s.%s' % (bins_folder, dll, get_so_ext()))) for dll in TARGET_DLLS
		)
		Loader.LOADED = True
		sys.stdout.write('Shared libs loaded!\n')
	
	@staticmethod
	def load_using_path():
		if Loader.LOADED:
			sys.stdout.write('Shared libs already loaded!\n')
			return
		Loader.SYSTEM, Loader.WINDOW, Loader.GRAPHICS, Loader.AUDIO, Loader.NETWORK = (
			ctypes.CDLL('%s.%s' % (l, get_so_ext())) for l in TARGET_DLLS
		)
		Loader.LOADED = True
		sys.stdout.write('Shared libs loaded!\n')
