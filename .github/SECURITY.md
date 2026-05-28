# Security Policy

## Reporting a Vulnerability

We take security seriously. This policy outlines how to report security issues.

### Private Disclosure Process

**Do not open public issues for security vulnerabilities.** Instead, use GitHub's
Security Advisory feature:

1. Navigate to the Security tab in the repository
2. Click "Report a vulnerability" to create a private security advisory
3. Provide detailed information about the vulnerability

### What to Include in Your Report

- **Vulnerability Type**: SQL Injection, XSS, CSRF, Authentication Bypass, etc.
- **Affected Component**: Which part of the system is vulnerable
- **Affected Versions**: Which version(s) contain the vulnerability
- **Description**: Clear explanation of the vulnerability
- **Steps to Reproduce**: Detailed instructions to demonstrate the issue
- **Impact Assessment**: What could an attacker accomplish?
- **Proof of Concept**: Code snippet (if safe to share)
- **Suggested Fix**: Optional remediation suggestion

## Response Timeline

| Event                    | Timeline                           |
| ------------------------ | ---------------------------------- |
| Initial Acknowledgment   | Within 48 hours                    |
| Vulnerability Assessment | Within 5 business days             |
| Fix Development          | Within 30 days for Critical/High   |
| Public Disclosure        | Before or with patch release       |

## Severity Levels

### Critical

- Remote code execution (RCE)
- Complete authentication bypass
- Exposure of sensitive data without authentication
- **Response**: Immediate, hotfix within 24-48 hours

### High

- Significant data exposure with limited access
- Authentication flaws requiring specific conditions
- Privilege escalation
- **Response**: Urgent, patch within 1-2 weeks

### Medium

- Information disclosure (non-sensitive data)
- Limited privilege escalation
- Vulnerabilities requiring user interaction
- **Response**: Standard, in next scheduled release

### Low

- Minor information leakage
- Hardening recommendations
- Best practice violations without direct impact
- **Response**: Standard, in next scheduled release

## Security Contacts

**Reporting a vulnerability:** Please report security issues through the project's
GitHub Security Advisory page:
<https://github.com/jonathan-kellerai/ood-math-handbook/security/advisories/new> — this
creates a private advisory visible only to the maintainer.
Do NOT open a public GitHub issue for security reports.
You will receive an acknowledgement within 5 business days.

**GitHub Security Advisory**: Use the Security tab

Last Updated: January 2026
