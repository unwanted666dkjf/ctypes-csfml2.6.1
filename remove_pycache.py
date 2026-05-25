import os
import shutil


def format_path(path):
	p = (
		''.join(c for c in path if c not in '\r\t\n\'\"')
		.replace('\\', '/')
		.replace('//', '/')
		.strip()
	)
	if p.endswith('/'):
		return p[:-1]
	return p


def remove_pycache(folder):
	for root, dirs, files in os.walk(format_path(folder)):
		for file in files:
			if not (file.endswith('.pyc') or file.endswith('.pyo')):
				continue
			filepath = format_path('%s/%s' % (root, file))
			os.remove(filepath)
		for dir in dirs:
			if '__pycache__' == dir:
				path = format_path('%s/%s' % (root, dir))
				shutil.rmtree(path)


def main():
	folder = 'csfml'
	remove_pycache(folder)


if __name__ == '__main__':
	main()
