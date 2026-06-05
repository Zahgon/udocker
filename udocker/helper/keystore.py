# -*- coding: utf-8 -*-
"""Management and tools for the keystore"""

import os
import json
import re

from udocker.helper.hostinfo import HostInfo
from udocker.utils.fileutil import FileUtil


class KeyStore(object):
    """Basic storage for authentication tokens to be used
    with dockerhub and private repositories
    """

    def __init__(self, keystore_file):
        """Initialize keystone"""
        self.keystore_file = keystore_file
        self.credential = {}

    def _verify_keystore(self):
        """Verify the keystore file and directory"""
        pass

    def _read_all(self):
        """Read all credentials from file"""
        try:
            with open(self.keystore_file, "r") as filep:
                return json.load(filep)
        except (IOError, OSError, ValueError):
            return {}

    def _shred(self):
        """Shred file content"""
        pass

    def _write_all(self, auths):
        """Write all credentials to file"""
        pass

    def get(self, url):
        """Get credential from keystore for given url"""
        auths = self._read_all()
        try:
            self.credential = auths[url]
            return self.credential["auth"]
        except KeyError:
            pass
        try:
            url = re.sub(r'https?://', '', url)
            self.credential = auths[url]
            return self.credential["auth"]
        except KeyError:
            pass
        return ""

    def put(self, url, credential, email):
        """Put credential in keystore for given url"""
        pass

    def delete(self, url):
        """Delete credential from keystore for given url"""
        pass

    def erase(self):
        """Delete all credentials from keystore"""
        pass
