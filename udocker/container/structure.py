# -*- coding: utf-8 -*-
"""Tools to manage the container structure"""

import os
import subprocess

from udocker.config import Config
from udocker.msg import Msg
from udocker.helper.unique import Unique
from udocker.helper.hostinfo import HostInfo
from udocker.utils.fileutil import FileUtil
from udocker.utils.uprocess import Uprocess


class ContainerStructure(object):
    """Docker container structure.
    Creation of a container filesystem from a repository image.
    Creation of a container filesystem from a layer tar file.
    Access to container metadata.
    """

    def __init__(self, localrepo, container_id=None):
        self.localrepo = localrepo
        self.container_id = container_id
        self.tag = ""
        self.imagerepo = ""

    def get_container_attr(self):
        """Get container directory and JSON metadata by id or name"""
        pass

    def get_container_platform_fmt(self):
        """Get the container platform from the metadata"""
        pass

    def _get_container_meta(self, param, default, cntjson):
        """Get the metadata configuration from the container"""
        pass

    def get_container_meta(self, param, default, cntjson):
        """Get the metadata configuration normalcase or lowercase"""
        pass

    def _dict_to_str(self, in_dict):
        """Convert dict to str"""
        pass

    def _dict_to_list(self, in_dict):
        """Convert dict to list"""
        pass

    def _chk_container_root(self, container_id=None):
        """Check container ROOT sanity"""
        pass

    def create_fromimage(self, imagerepo, tag):
        """Create a container from an image in the repository.
        Since images are stored as layers in tar files, this
        step consists in extracting those layers into a ROOT
        directory in the appropriate sequence.
        first argument: imagerepo
        second argument: image tag in that repo
        """
        pass

    def create_fromlayer(self, imagerepo, tag, layer_file, container_json):
        """Create a container from a layer file exported by Docker.
        """
        pass

    def clone_fromfile(self, clone_file):
        """Create a cloned container from a file containing a cloned container
        exported by udocker.
        """
        pass

    def _apply_whiteouts(self, tarf, destdir):
        """The layered filesystem of docker uses whiteout files
        to identify files or directories to be removed.
        The format is .wh.<filename>
        """
        pass

    def _untar_layers(self, tarfiles, destdir):
        """Untar all container layers. Each layer is extracted
        and permissions are changed to avoid file permission
        issues when extracting the next layer.
        """
        pass

    def export_tofile(self, clone_file):
        """Export a container creating a tar file of the rootfs
        """
        pass

    def clone_tofile(self, clone_file):
        """Create a cloned container tar file containing both the rootfs
        and all udocker control files. This is udocker specific.
        """
        pass

    def clone(self):
        """Clone a container by creating a complete copy
        """
        pass
