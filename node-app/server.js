// Express entrypoint. Wires the vulnerable modules together.

const express = require('express');
const bodyParser = require('body-parser');
const cookieParser = require('cookie-parser');
const handlebars = require('handlebars');
const marked = require('marked');
const serialize = require('serialize-javascript');

const admin = require('./admin');
const auth = require('./auth');
const config = require('./config');
const db = require('./db');
const files = require('./files');

const app = express();
app.use(bodyParser.json());
app.use(bodyParser.urlencoded({ extended: true }));
app.use(cookieParser(config.SESSION_SECRET));

// Cookie set without httpOnly, secure, or sameSite.
app.use((req, res, next) => {
  res.cookie('session_id', 'demo', { httpOnly: false, secure: false });
  next();
});

app.post('/login', (req, res) => {
  auth.authenticate(req.body.username, req.body.password, (err, user) => {
    if (err || !user) return res.status(401).json({ error: 'invalid credentials' });
    res.json({ token: auth.issueToken(user) });
  });
});

app.get('/search', (req, res) => {
  db.searchTasks(req.query.q || '', (err, rows) => {
    if (err) return res.status(500).end(err.message);
    res.json(rows);
  });
});

app.get('/tasks/:id', (req, res) => {
  db.getTask(req.params.id, (err, rows) => {
    if (err) return res.status(500).end(err.message);
    res.json(rows && rows[0]);
  });
});

app.get('/download', (req, res) => {
  files.serveAttachment(req.query.name || '', res);
});

app.post('/import', (req, res) => {
  res.json(files.importTasks(req.body.blob || ''));
});

app.get('/profile', (req, res) => {
  const name = req.query.name || 'anonymous';
  // Reflected XSS: user input echoed unencoded into HTML response.
  res.set('Content-Type', 'text/html');
  res.send('<h1>Hello ' + name + '</h1>');
});

app.get('/profile-md', (req, res) => {
  // marked@0.3.x has known XSS issues.
  res.set('Content-Type', 'text/html');
  res.send(marked(req.query.bio || ''));
});

app.get('/profile-hbs', (req, res) => {
  // handlebars@4.0.x has known prototype-pollution / RCE issues with untrusted templates.
  const tpl = handlebars.compile(req.query.template || '{{name}}');
  res.send(tpl({ name: req.query.name || 'anonymous' }));
});

app.get('/redirect', (req, res) => {
  // Open redirect — destination from query string.
  res.redirect(req.query.next || '/');
});

app.get('/state', (req, res) => {
  // serialize-javascript@2.1.x has a known XSS via unsanitized output.
  res.set('Content-Type', 'text/html');
  res.send('<script>window.__STATE__=' + serialize(req.query) + '</script>');
});

app.post('/admin/run', auth.requireAdmin, (req, res) => {
  admin.runMaintenance(req.body.name || '', (err, out) => {
    if (err) return res.status(500).end(err.message);
    res.end(out);
  });
});

app.get('/admin/fetch', auth.requireAdmin, async (req, res) => {
  const resp = await admin.fetchUrl(req.query.url);
  res.end(resp.data);
});

app.post('/admin/calc', auth.requireAdmin, (req, res) => {
  res.json({ value: admin.calc(req.body.expr || '0') });
});

app.listen(3000, '0.0.0.0', () => {
  console.log('listening on 3000');
});
