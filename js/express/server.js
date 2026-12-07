// server.js: Express routing basics
//
// Description:
// Routing basics in Express 5: built-in body parsers, route and query
// parameters, and JSON and text responses.
//
// Author: id774 (More info: https://id774.net)
// Source Code: https://github.com/id774/sandbox
// License: The GPL version 3, or LGPL version 3 (Dual License).
// Contact: idnanashi@gmail.com
//
// Usage:
//     npm install
//     node server.js
//
// Requirements:
// - Node.js 18 or later
// - Express 5.2.1 or later within the 5.x line
//
// Notes:
// - Serves HTTP on port 3000.
// - No external service, database, or credential is needed.

import express from 'express';

const app = express();

// Body parsers are built in now, so no body-parser dependency is needed.
app.use(express.json());
app.use(express.urlencoded({ extended: true }));

app.get('/', (req, res) => {
  res.send('hello express');
});

app.get('/users/:id', (req, res) => {
  const { id } = req.params;
  if (!/^\d+$/.test(id)) {
    return res.status(400).json({ error: 'id must be numeric' });
  }
  res.json({ id: Number(id), name: `user ${id}`, verbose: req.query.verbose === 'true' });
});

// Express 5 path syntax: named wildcard instead of a bare '*'.
app.get('/files/*splat', (req, res) => {
  res.type('text/plain').send(`serving ${req.params.splat.join('/')}`);
});

// An async handler that rejects: in Express 5 the rejection reaches the error
// middleware below without a try/catch or next(err).
app.get('/remote', async (req, res) => {
  const upstream = await fetch('https://jsonplaceholder.typicode.com/users/1');
  if (!upstream.ok) throw new Error(`upstream returned ${upstream.status}`);
  res.json(await upstream.json());
});

app.route('/notes')
  .get((req, res) => res.json([]))
  .post((req, res) => res.status(201).json({ ...req.body, id: 1 }));

// Four arguments identify this as the error handler. It has to come last.
app.use((err, req, res, next) => {
  console.error(err);
  res.status(500).json({ error: err.message });
});

app.listen(3000, () => {
  console.log('listening on http://localhost:3000/');
});
