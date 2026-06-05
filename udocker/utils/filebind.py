# -*- coding: utf-8 -*-
"""File bind inside containers"""

import os

from udocker.msg import Msg
from udocker.utils.fileutil import FileUtil


class FileBind(object):
    """Alternative method to allow host files to be visible inside
    a container when binding of files is not possible such as when
    using rootless namespaces.
    """

    bind_dir = "/.bind_host_files"
    orig_dir = "/.bind_orig_files"

    def __init__(self, localrepo, container_id):
        self.localrepo = localrepo               # LocalRepository object
        self.container_id = container_id         # Container id
        self.container_dir = os.path.realpath(self.localrepo.cd_container(container_id))
        self.container_root = self.container_dir + "/ROOT"
        self.container_bind_dir = self.container_root + self.bind_dir
        self.container_orig_dir = self.container_dir + self.orig_dir
        self.host_bind_dir = None

    def setup(self):
        """Prepare container for FileBind"""
        pass

    def restore(self, force=False):
        """Restore container files after FileBind"""
        pass

    def start(self, files_list=None):
        """Prepare host files to be made available inside container
        files_list: is the initial list of files to be made available
        returns: the directory that holds the files and that must be
                 binded inside the container
        """
        pass

    def set_list(self, files_list):
        """setup links for a list of files"""
        pass

    def set_file(self, host_file, cont_file):
        """Prepare individual file mapping"""
        pass

    def add_file(self, host_file, cont_file):
        """Add file to be made available inside container"""
        pass

    def get_path(self, cont_file):
        """Get real path of file in container self.host_bind_dir"""
        pass

    def finish(self):
        """Cleanup after run"""
        pass
