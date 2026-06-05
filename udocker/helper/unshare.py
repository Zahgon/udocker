# -*- coding: utf-8 -*-
"""Basic unshare for udocker maintenance"""

import os
import ctypes
import subprocess

from udocker.msg import Msg
from udocker.helper.hostinfo import HostInfo
from udocker.helper.nixauth import NixAuthentication


class Unshare(object):
    """Place a process in a namespace"""

    CLONE_NEWNS = 0x20000
    CLONE_NEWUTS = 0x4000000
    CLONE_NEWIPC = 0x8000000
    CLONE_NEWUSER = 0x10000000
    CLONE_NEWPID = 0x20000000
    CLONE_NEWNET = 0x40000000

    def unshare(self, flags):
        """Python implementation of unshare"""
        pass

    def namespace_exec(self, method, flags=CLONE_NEWUSER):
        """Execute command in namespace"""
        pass
