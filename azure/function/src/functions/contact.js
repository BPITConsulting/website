'use strict';
const { app } = require('@azure/functions');
const { handle } = require('../lib/handler');
const { sendMail } = require('../lib/graph');

app.http('contact', {
  methods: ['POST', 'OPTIONS'],
  authLevel: 'anonymous',
  handler: (request, context) => handle(request, {
    env: process.env,
    sendMail: (from, message) => sendMail(from, message),
    log: (msg, level) => (level === 'error' ? context.error(msg) : context.log(msg)),
  }),
});
