"""Admin / diagnostics endpoints.

Command injection, code injection, SSRF, disabled TLS verification.
"""

import os
import subprocess

import paramiko
import requests


def run_maintenance(name):
    return _do_maintenance(name)


def restart_service(service):
    return _do_restart(service)


def fetch_url(url):
    # SSRF: server-side fetch of a user-supplied URL.
    # verify=False disables TLS certificate validation.
    resp = requests.get(url, verify=False, timeout=5)
    return resp.text


def fetch_internal(host):
    resp = requests.get("http://" + host + "/healthz", verify=False)
    return resp.text


def eval_expression(expr):
    return _dynamic(expr)


def exec_script(src):
    _dynamic_run(src)


def _do_maintenance(name):
    # shell=True with user-controlled argument — classic command injection.
    return subprocess.check_output("scripts/run_task.sh " + name, shell=True)


def _do_restart(service):
    # os.system with user input.
    return os.system("systemctl restart " + service)


def _dynamic(expr):
    # eval() on a user expression — arbitrary code execution.
    return eval(expr)


def _dynamic_run(src):
    # exec() on a user-supplied script body — arbitrary code execution.
    exec(src)


def run_remote(host, username, password, command):
    # Auto-add unknown host keys defeats MITM protections.
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    client.connect(host, username=username, password=password)
    _, stdout, _ = client.exec_command(command)
    return stdout.read()
