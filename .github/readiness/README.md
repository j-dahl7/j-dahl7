# Readiness download verification

This directory holds the published checksum file for the [fall readiness package](https://nineliveszerotrust.com/review/microsoft-security-readiness-fall-2026/lab/). It covers the archive and the separately downloaded files. The digest pinned in the signing workflow must match this reviewed copy exactly, including line endings.

The signing job takes no arguments. It runs on the main branch at the owner's request and uses the GitHub Actions identity through Sigstore. The job verifies the resulting proof and checks that altered bytes are rejected. No permanent signing key is needed. The public log records the workflow identity and the digest.

Download `SHA256SUMS.txt` and `SHA256SUMS.sigstore.json` from the package page. Use Cosign 3 to verify the checksum file before trusting any digest.

```sh
cosign verify-blob --bundle SHA256SUMS.sigstore.json \
  --certificate-identity 'https://github.com/j-dahl7/j-dahl7/.github/workflows/sign-readiness.yml@refs/heads/main' \
  --certificate-oidc-issuer 'https://token.actions.githubusercontent.com' SHA256SUMS.txt
```

Then check the SHA-256 of each downloaded file against its own entry. Keep the original filenames. The signature authenticates the publisher and the manifest. Review scripts separately before running them.
