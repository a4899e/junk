"""Attachment + import handling.

Path traversal, unsafe deserialization, and unsafe YAML loading.
"""

import os
import pickle
import tempfile

import yaml
from flask import send_file


ATTACHMENT_ROOT = "/var/app/attachments"


def serve_attachment(name):
    # Path traversal: no normalization or containment check.
    path = os.path.join(ATTACHMENT_ROOT, name)
    return send_file(path)


def serve_attachment_open(name):
    # Alternate code path that reads the file directly.
    path = ATTACHMENT_ROOT + "/" + name
    with open(path, "rb") as fh:
        return fh.read()


def import_tasks(blob):
    # Deserialization of untrusted bytes — RCE primitive (Bandit B301).
    return pickle.loads(blob)


def preview_task(text):
    # yaml.load without SafeLoader — older PyYAML executes !!python/object tags.
    return yaml.load(text)


def stash_temp(content):
    # tempfile.mktemp is racy — Bandit B306.
    path = tempfile.mktemp(suffix=".upload")
    with open(path, "wb") as fh:
        fh.write(content)
    return path
