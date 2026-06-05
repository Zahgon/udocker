# -*- coding: utf-8 -*-
"""Create, store and reset container mountpoints"""

import os
import stat

from udocker.msg import Msg
from udocker.utils.fileutil import FileUtil


class MountPoint(object):
    """Create, store and reset container mountpoints"""

    orig_dir = "/.mountpoints"

    def __init__(self, localrepo, container_id):
        self.localrepo = localrepo               # LocalRepository object
        self.container_id = container_id         # Container id
        self.mountpoints = {}
        self.container_dir = os.path.realpath(self.localrepo.cd_container(container_id))
        self.container_root = self.container_dir + "/ROOT"
        self.mountpoints_orig_dir = self.container_dir + self.orig_dir
        self.setup()

    def setup(self):
        """Prepare container for mountpoints"""
        pass

    def add(self, cont_path):
        """Add a container relative pathname as destination mountpoint"""
        pass

    def delete(self, cont_path):
        """Delete container mountpoint"""
        pass

    def delete_all(self):
        """Delete all mountpoints"""
        pass

    def create(self, host_path, cont_path):
        """Create mountpoint"""
        pass

    def save(self, cont_path):
        """Save one mountpoint"""
        pass

    def save_all(self):
        """Save all mountpoints"""
        pass

    def load_all(self):
        """Load all mountpoints"""
        pass

    def restore(self):
        """Restore container reverting mountpoints"""
        pass
