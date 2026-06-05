# -*- coding: utf-8 -*-
"""Information about the host"""

import os
import re
import pwd
import platform

from udocker.genstr import is_genstr
from udocker.utils.uprocess import Uprocess
from udocker.helper.archinfo import ArchInfo


class HostInfo(ArchInfo):
    """Get information from the host system"""
    uid = os.getuid()
    gid = os.getgid()

    def username(self):
        """Get username"""
        pass

    def arch(self, target="UDOCKER"):
        """Get the host system architecture"""
        machine = platform.machine()
        arch = self.get_arch("uname", machine, target)
        return arch[0] if arch[0] else ""

    def osversion(self):
        """Get operating system"""
        try:
            return platform.system().lower()
        except (NameError, AttributeError):
            return ""

    def oskernel(self):
        """Get operating system"""
        pass

    def oskernel_isgreater(self, version):
        """Compare kernel version is greater or equal than ref_version
        version: list [int, int, int]
        """
        pass

    def parse_platform(self, platform_in):
        """Convert a platform string or dict into (os, architecture, variant)"""
        if isinstance(platform_in, dict):
            p_os = ""
            p_architecture = ""
            p_variant = ""
            for (key, val) in platform_in.items():
                if key == "os":
                    p_os = val.lower()
                elif key == "architecture":
                    p_architecture = val.lower()
                elif key == "variant":
                    p_variant = val.lower()
            return (p_os, p_architecture, p_variant)
        if isinstance(platform_in, str):
            try:
                (p_os, p_architecture, p_variant) = platform_in.lower().split("/")
                return (p_os, p_architecture, p_variant)
            except ValueError:
                try:
                    (p_os, p_architecture) = platform_in.split("/")
                    return (p_os, p_architecture, "")
                except ValueError:
                    return (platform_in.strip(), "", "")
        return ("", "", "")

    def platform_to_str(self, platform_in):
        """Parse platform and return a string with os/architecture/variant"""
        parsed_platform = self.parse_platform(platform_in)
        if parsed_platform[2]:
            return "%s/%s/%s" % parsed_platform
        if parsed_platform[1]:
            return "%s/%s" % parsed_platform[0:2]
        return parsed_platform[0]

    def platform(self, return_str=True):
        """get docker platform os/architecture/variant"""
        architecture = self.arch("docker")
        host_platform = self.osversion() + "/" + architecture
        if return_str:
            return host_platform.lower()
        return self.parse_platform(host_platform)

    def is_same_platform(self, platform_in):
        """Compare some platform against the host platform"""
        pass

    def cmd_has_option(self, executable, search_option, arg=None):
        """Check if executable has a given cli option"""
        pass

    def termsize(self):
        """Get guest operating system terminal size"""
        pass
