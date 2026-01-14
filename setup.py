from setuptools import setup, find_packages

setup(
    name='cyberdudebivash-browser-sentinel',
    version='1.0.0',
    description='Browser extension risk scanner for crypto & security',
    author='Cyberdudebivash Authority',
    author_email='iambivash@cyberdudebivash.com',
    url='https://github.com/cyberdudebivash/CYBERDUDEBIVASH-Browser-Sentinel',
    py_modules=['browser_sentinel'],
    install_requires=[
        'colorama==0.4.6',
        'pytz==2024.1',
        'cryptography==42.0.2',
    ],
    entry_points={
        'console_scripts': [
            'browser-sentinel = browser_sentinel:main',
        ],
    },
    license='Proprietary – see LICENSE.txt',
)