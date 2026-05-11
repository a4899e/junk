// Attachment + import handling. Path traversal + unsafe deserialization.

const fs = require('fs');
const path = require('path');
const vm = require('vm');

const config = require('./config');

function serveAttachment(name, res) {
  // Path traversal: no containment check.
  const full = path.join(config.ATTACHMENT_ROOT, name);
  res.sendFile(full);
}

function readAttachmentSync(name) {
  // String-concat path then read — same traversal.
  return fs.readFileSync(config.ATTACHMENT_ROOT + '/' + name);
}

function importTasks(blob) {
  // Untrusted input fed to vm.runInThisContext — arbitrary code execution.
  return vm.runInThisContext('(' + blob + ')');
}

module.exports = { serveAttachment, readAttachmentSync, importTasks };
