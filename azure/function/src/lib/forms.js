'use strict';
// Which fields each form on the website may send, with the label used in the e-mail.
// Anything not listed here is ignored.

const FORMS = {
  contact: {
    title: 'Contactformulier',
    fields: [
      { name: 'name', label: 'Naam', required: true, max: 100 },
      { name: 'company', label: 'Bedrijf', max: 150 },
      { name: 'email', label: 'E-mail', required: true, max: 254, type: 'email' },
      { name: 'phone', label: 'Telefoon', max: 40 },
      { name: 'subject', label: 'Onderwerp', required: true, max: 150 },
      { name: 'question', label: 'Vraag', required: true, max: 5000, multiline: true },
    ],
    files: null,
  },
  print: {
    title: '3D-print aanvraag',
    fields: [
      { name: 'customer', label: 'Klant', max: 40 },
      { name: 'name', label: 'Naam', required: true, max: 100 },
      { name: 'vat', label: 'BTW-nummer', max: 30 },
      { name: 'email', label: 'E-mail', required: true, max: 254, type: 'email' },
      { name: 'phone', label: 'Telefoon', max: 40 },
      { name: 'address', label: 'Leveradres', required: true, max: 300 },
      { name: 'filament', label: 'Filament', max: 40 },
      { name: 'color', label: 'Kleur', max: 40 },
      { name: 'subject', label: 'Onderwerp', required: true, max: 150 },
      { name: 'notes', label: 'Toelichting', max: 5000, multiline: true },
    ],
    // Microsoft Graph accepts at most 4 MB per sendMail request; base64 adds a third.
    files: { field: 'files', maxCount: 3, maxTotalBytes: 3 * 1024 * 1024, extensions: ['stl', '3mf', 'step', 'stp', 'obj', 'zip', 'png', 'jpg', 'jpeg', 'pdf'] },
  },
};

module.exports = { FORMS };
