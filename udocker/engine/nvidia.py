# -*- coding: utf-8 -*-
"""Manage setting nvidia"""

import os
import stat
import glob
import re
import shutil

from udocker.msg import Msg
from udocker.config import Config
from udocker.utils.fileutil import FileUtil
from udocker.utils.uprocess import Uprocess


class NvidiaMode(object):
    """nvidia-docker like functionality for udocker.
    Make nvidia host libraries available within udocker, this is achieved
    by copy them into the container so that the execution modes that need
    to change libraries may work properly.
    """

    def __init__(self, localrepo, container_id):
        self.localrepo = localrepo               # LocalRepository object
        self.container_id = container_id         # Container id
        self.container_dir = self.localrepo.cd_container(container_id)
        self.container_root = self.container_dir + "/ROOT"
        self._container_nvidia_set = self.container_dir + "/nvidia"
        self._nvidia_main_libs = ("libnvidia-cfg.so", "libcuda.so", )

    def _files_exist(self, cont_dst_dir, files_list):
        """Verify if files already exists"""
        pass

    def _copy_files(self, host_src_dir, cont_dst_dir, files_list, force=False):
        """copy or link file to destination creating directories as needed"""
        pass

    def _get_nvidia_libs(self, host_dir):
        """Expand the library files to include the versions"""
        pass

    def _find_host_dir_ldconfig(self, arch=""):
        """Find host nvidia libraries via ldconfig"""
        pass

    def _find_host_dir_ldpath(self, library_path):
        """Find host nvidia libraries via path"""
        pass

    def _find_host_dir(self):
        """Find the location of the host nvidia libraries"""
        pass

    def _find_cont_dir(self):
        """Find the location of the host target directory for libraries"""
        pass

    def _installation_exists(self, nvi_host_dir_list, nvi_cont_dir):
        """Container has files from previous nvidia installation"""
        pass

    def set_mode(self, force=False):
        """Set nvidia mode"""
        pass

    def get_mode(self):
        """Get nvidia mode"""
        pass

    def get_devices(self):
        """Get list of nvidia devices related to cuda"""
        pass
