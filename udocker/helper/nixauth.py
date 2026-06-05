# -*- coding: utf-8 -*-
"""Linux utilities, authentication"""

import re
import pwd
import grp

from udocker.helper.hostinfo import HostInfo
from udocker.utils.fileutil import FileUtil


class NixAuthentication(object):
    """Provides abstraction and useful methods to manage
    passwd and group based authentication, both for the
    host system and for the container.
    If passwd_file and group_file are None then the host
    system authentication databases are used.
    """

    def __init__(self, passwd_file=None, group_file=None,
                 subuid_file=None, subgid_file=None):
        self.passwd_file = passwd_file
        self.group_file = group_file
        self.subuid_file = subuid_file
        self.subgid_file = subgid_file
        if not self.subuid_file:
            self.subuid_file = "/etc/subuid"
        if not self.subgid_file:
            self.subgid_file = "/etc/subgid"

    def _user_in_subid(self, sub_file, wanted_user):
        """get user information from the host /etc/sub*"""
        pass

    def user_in_subuid(self, wanted_user):
        """Find if wanted_user is in /etc/subuid"""
        pass

    def user_in_subgid(self, wanted_user):
        """Find if wanted_user is in /etc/subgid"""
        pass

    def _get_user_from_host(self, wanted_user):
        """get user information from the host /etc/passwd"""
        pass

    def _get_group_from_host(self, wanted_group):
        """get group information from the host /etc/group"""
        pass

    def _get_user_from_file(self, wanted_user):
        """Get user from a passwd file"""
        pass

    def _get_group_from_file(self, wanted_group):
        """Get group from a group file"""
        pass

    def add_user(self, user, passw, uid, gid, gecos,
                 home, shell):
        """Add a *nix user to a /etc/passwd file"""
        pass

    def add_group(self, group, gid, users=None):
        """Add a group to a /etc/passwd file"""
        pass

    def get_user(self, wanted_user):
        """Get host or container user"""
        pass

    def get_group(self, wanted_group):
        """Get host or container group"""
        pass

    def get_home(self):
        """Get host or container home directory"""
        pass
