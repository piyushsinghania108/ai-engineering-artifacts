# Security Policy
# ================

## Reporting a Vulnerability

If you discover a security vulnerability in this project, please report it responsibly.

**DO NOT** open a public GitHub issue for security vulnerabilities.

### How to Report

1. Email: security@your-org.com (replace with your actual security contact)
2. Include:
   - Description of the vulnerability
   - Steps to reproduce
   - Potential impact
   - Suggested fix (if available)

### Response Timeline

| Stage | Timeline |
|-------|----------|
| Acknowledgment | Within 24 hours |
| Initial assessment | Within 72 hours |
| Fix for Critical | Within 7 days |
| Fix for High | Within 14 days |
| Fix for Medium/Low | Within 30 days |

## Security Measures

### In This Repository

- **Dependency scanning:** Dependabot configured for automated updates
- **Secret scanning:** GitHub secret scanning enabled
- **SAST:** Bandit static analysis in CI/CD pipeline
- **Container scanning:** Docker image vulnerability scanning
- **Branch protection:** Main branch requires PR review + passing CI

### In Production

- **Injection defense:** XML boundaries + system rules in all prompts
- **PII redaction:** Automatic detection and redaction of personal data
- **Least-privilege tools:** All tool access scoped to minimum required permissions
- **Immutable audit logs:** Append-only logging for all AI requests
- **Encryption:** TLS in transit, AES-256 at rest
- **Access control:** Role-based access for all production systems

## Supported Versions

| Version | Supported |
|---------|-----------|
| Latest | ✅ |
| Previous | Security fixes only |
| Older | ❌ Not supported |
