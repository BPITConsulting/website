'use strict';
// Error messages shown on the website, in the language of the page.

const MESSAGES = {
  nl: {
    required: (label) => `Vul het veld "${label}" in`,
    tooLong: (label, max) => `Het veld "${label}" mag hoogstens ${max} tekens bevatten`,
    email: 'Vul een geldig e-mailadres in',
    form: 'Onbekend formulier',
    tooMany: (n) => `Voeg hoogstens ${n} bestanden toe`,
    tooBig: (mb) => `De bestanden mogen samen hoogstens ${mb} MB zijn`,
    fileType: (name, list) => `"${name}" is geen toegelaten bestandstype (${list})`,
    rate: 'U verstuurde net al enkele berichten. Probeer het over enkele minuten opnieuw',
    body: 'Het bericht is te groot',
  },
  en: {
    required: (label) => `Please fill in "${label}"`,
    tooLong: (label, max) => `"${label}" can be at most ${max} characters`,
    email: 'Please enter a valid e-mail address',
    form: 'Unknown form',
    tooMany: (n) => `Attach at most ${n} files`,
    tooBig: (mb) => `The files can be at most ${mb} MB together`,
    fileType: (name, list) => `"${name}" is not an allowed file type (${list})`,
    rate: 'You just sent several messages. Please try again in a few minutes',
    body: 'The message is too large',
  },
};

// Field labels in English, for error messages on the English pages.
const LABELS_EN = {
  Naam: 'Name', Bedrijf: 'Company', Telefoon: 'Phone', Onderwerp: 'Subject', Vraag: 'Your question',
  Klant: 'Customer', 'BTW-nummer': 'VAT number', Leveradres: 'Delivery address', Kleur: 'Colour', Toelichting: 'Notes',
};

function messages(lang) {
  return lang === 'en' ? MESSAGES.en : MESSAGES.nl;
}

function label(field, lang) {
  return lang === 'en' ? LABELS_EN[field.label] || field.label : field.label;
}

module.exports = { messages, label };
