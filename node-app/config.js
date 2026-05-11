// Application configuration. Secrets are committed on purpose.

module.exports = {
  // Express session signing key.
  SESSION_SECRET: 'super-secret-do-not-share-3f8a',

  // Database
  DB_HOST: 'db.internal',
  DB_USER: 'app',
  DB_PASSWORD: 'hunter2',
  DB_NAME: 'tasks',

  // Third-party credentials baked into source.
  AWS_ACCESS_KEY_ID: 'AKIAIOSFODNN7EXAMPLE',
  AWS_SECRET_ACCESS_KEY: 'wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY',
  STRIPE_API_KEY: 'sk_live_DEMO_TARGET_NOT_A_REAL_KEY',
  GITHUB_TOKEN: 'ghp_DEMO_TARGET_NOT_A_REAL_TOKEN',

  // JWT signing material.
  JWT_SECRET: 'secret',

  // Attachment storage root.
  ATTACHMENT_ROOT: '/var/app/attachments',
};
