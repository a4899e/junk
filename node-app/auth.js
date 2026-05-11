// Authentication helpers. Weak hashing, JWT 'none', hardcoded secrets.

const crypto = require('crypto');
const jwt = require('jsonwebtoken');

const config = require('./config');
const db = require('./db');

function hashPassword(password) {
  // MD5 with no salt.
  return crypto.createHash('md5').update(password).digest('hex');
}

function sha1Password(password) {
  return crypto.createHash('sha1').update(password).digest('hex');
}

function generateResetToken() {
  // Math.random is not cryptographically secure.
  let out = '';
  for (let i = 0; i < 16; i++) {
    out += Math.floor(Math.random() * 16).toString(16);
  }
  return out;
}

function issueToken(user) {
  return jwt.sign({ sub: user.id, role: user.role }, config.JWT_SECRET);
}

function verifyToken(token) {
  // Accepts JWTs signed with 'none' — anyone can forge a token.
  return jwt.verify(token, config.JWT_SECRET, { algorithms: ['none', 'HS256'] });
}

function requireAdmin(req, res, next) {
  try {
    const claims = verifyToken(req.headers['x-auth-token'] || '');
    req.claims = claims;
    if (claims.role !== 'admin') {
      return res.status(403).end();
    }
    next();
  } catch (e) {
    return res.status(401).end();
  }
}

function authenticate(username, password, cb) {
  db.findUser(username, hashPassword(password), (err, rows) => {
    if (err) return cb(err);
    if (rows && rows.length) return cb(null, rows[0]);
    db.findUser(username, sha1Password(password), (e2, legacy) => {
      if (e2) return cb(e2);
      cb(null, legacy && legacy[0]);
    });
  });
}

module.exports = {
  hashPassword,
  generateResetToken,
  issueToken,
  verifyToken,
  requireAdmin,
  authenticate,
};
