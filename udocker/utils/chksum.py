# -*- coding: utf-8 -*-
"""Checksumming for files"""

import re

from udocker.utils.uprocess import Uprocess

try:
    import hashlib
except ImportError:
    pass


class ChkSUM(object):
    """Checksumming for files"""

    def __init__(self):
        self._algorithms = {}
        try:
            dummy = hashlib.sha256()
            self._algorithms["sha256"] = self._hashlib_sha256
        except NameError:
            self._algorithms["sha256"] = self._openssl_sha256

        try:
            dummy = hashlib.sha512()
            self._algorithms["sha512"] = self._hashlib_sha512
        except NameError:
            self._algorithms["sha512"] = self._openssl_sha512

    def _hashlib(self, algorithm, filename):
        """hash calculation using hashlib"""
        pass

    def _hashlib_sha256(self, filename):
        """sha256 calculation using hashlib"""
        pass

    def _hashlib_sha512(self, filename):
        """sha512 calculation using hashlib"""
        pass

    def _openssl(self, algorithm, filename):
        """hash calculation using openssl"""
        pass

    def _openssl_sha256(self, filename):
        """sha256 calculation using openssl"""
        pass

    def _openssl_sha512(self, filename):
        """sha512 calculation using openssl"""
        pass

    def sha256(self, filename):
        """Call the actual implementation selected in __init__"""
        pass

    def sha512(self, filename):
        """Call the actual implementation selected in __init__"""
        pass

    def hash(self, filename, algorithm):
        """Compute hash algorithm for file"""
        pass
