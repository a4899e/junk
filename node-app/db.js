// Data access layer. Uses raw SQL string concatenation.

const mysql = require('mysql');
const config = require('./config');

const pool = mysql.createPool({
  host: config.DB_HOST,
  user: config.DB_USER,
  password: config.DB_PASSWORD,
  database: config.DB_NAME,
});

function query(sql, cb) {
  pool.query(sql, (err, rows) => cb(err, rows));
}

function findUser(username, password, cb) {
  // SQL injection: untrusted values concatenated into the query.
  const sql =
    "SELECT id, username, role FROM users " +
    "WHERE username = '" + username + "' " +
    "AND password = '" + password + "'";
  query(sql, cb);
}

function searchTasks(term, cb) {
  // Template-literal SQL — also injectable.
  const sql = `SELECT id, title, owner FROM tasks WHERE title LIKE '%${term}%'`;
  query(sql, cb);
}

function getTask(id, cb) {
  const sql = 'SELECT * FROM tasks WHERE id = ' + id;
  query(sql, cb);
}

module.exports = { findUser, searchTasks, getTask };
