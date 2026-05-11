// Admin endpoints. Command injection, code injection, SSRF.

const { exec } = require('child_process');
const axios = require('axios');
const https = require('https');

function runMaintenance(name, cb) {
  _runShell('scripts/run_task.sh ' + name, cb);
}

function restartService(service, cb) {
  _runShell(`systemctl restart ${service}`, cb);
}

function fetchUrl(url) {
  // SSRF + TLS verification disabled.
  const insecure = new https.Agent({ rejectUnauthorized: false });
  return axios.get(url, { httpsAgent: insecure, timeout: 5000 });
}

function fetchInternal(host) {
  return axios.get('http://' + host + '/healthz');
}

function calc(expr) {
  return _dynamic(expr);
}

function _runShell(cmd, cb) {
  // child_process.exec with concatenated user input — command injection.
  exec(cmd, (err, stdout) => cb && cb(err, stdout));
}

function _dynamic(expr) {
  // Server-side eval of a user-supplied expression — arbitrary code execution.
  // eslint-disable-next-line no-eval
  return eval(expr);
}

module.exports = {
  runMaintenance,
  restartService,
  fetchUrl,
  fetchInternal,
  calc,
};
