from setuptools import setup, find_packages
import io


setup(
	name='ctypes_csfml',
	version='0.1',
	license='MIT',
	packages=find_packages(),
	python_requires='>=2.7',
	description='ctypes wrapper for CSFML 2.6.1',
	long_description=io.open('README.md', encoding='utf-8').read(),
	long_description_content_type='text/markdown',
)
