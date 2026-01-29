#!/usr/bin/env python
# -*- encoding: utf-8 -*-
"""
setup.py
A module that installs gcf as a module
"""
from glob import glob
from os.path import basename, splitext

from setuptools import find_packages, setup

setup(
    name='gcf',
    version='1.0.0',
    license='MIT',
    description='Cloud Function test',
    author='UGRC',
    author_email='ugrc@utah.gov',
    url='https://github.com/jacobdadams/gcf_test',
    # packages=find_packages('gcf'),
    packages=['gcf'],
    # package_dir={'': 'gcf'},
    py_modules=[splitext(basename(path))[0] for path in glob('gcf/*.py')],
    include_package_data=True,
    zip_safe=True,
    classifiers=[
        # complete classifier list: http://pypi.python.org/pypi?%3Aaction=list_classifiers
        'Development Status :: 5 - Production/Stable',
        'Intended Audience :: Developers',
        'Topic :: Utilities',
    ],
    project_urls={
        'Issue Tracker': 'https://github.com/jacobdadams/gcf_test/issues',
    },
    keywords=['gis'],
    install_requires=['arcgis==1.9.*'],
    extras_require={
        'tests': [
            'pylint-quotes~=0.2',
            'pylint~=2.11',
            'pytest-cov~=3.0',
            'pytest-instafail~=0.4',
            'pytest-isort~=2.0',
            'pytest-pylint~=0.18',
            'pytest-watch~=4.2',
            'pytest~=6.0',
            'yapf~=0.31',
        ]
    },
    setup_requires=[
        'pytest-runner',
    ],
    entry_points={'console_scripts': [
        'gcf_test = gcf.main:hello',
    ]},
)
