# Security Policy

This is an early-stage educational and research repository; prototype code is not assumed production-ready or clinically safe.

## Report a vulnerability
Do not publish credentials, patient data or exploitable details in a public issue. Use GitHub private vulnerability reporting if enabled. Otherwise contact the owner through a verified private GitHub channel. Include affected path/commit, impact, conditions, safe reproduction and mitigation if known.

## Exposed secrets or sensitive data
Immediately revoke/rotate exposed credentials, inspect logs and access history, remove the material from active code and history as appropriate, and assess notification obligations. Deleting a secret from the latest commit does not make it safe.

Never commit API keys, passwords, tokens, private keys, patient identifiers, medical records or confidential datasets. Only the latest default-branch state is supported for security fixes while the project remains an early-stage prototype.
