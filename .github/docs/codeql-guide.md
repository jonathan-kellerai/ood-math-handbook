# CodeQL Configuration Guide

This guide provides detailed documentation for the CodeQL configuration
used in this project.

## Overview

CodeQL is a semantic code analysis engine that helps identify security
vulnerabilities and coding errors. Our configuration file
(`.github/codeql-config.yml`) controls which code is analyzed and how.

## Configuration Reference

### Valid Configuration Keys

CodeQL configuration files support the following keys:

- **name**: Configuration name (descriptive)
- **queries**: Query suites or packs to run
- **packs**: Alternative to queries for specifying query packs
- **paths**: Array of paths to include in analysis
- **paths-ignore**: Array of paths to exclude from analysis
- **disable-default-queries**: Boolean to disable default queries

### Invalid Keys (Common Mistakes)

These keys are often mistakenly added to the config file but belong
elsewhere:

- **languages**: Specify in the workflow file, not here
- **custom-queries**: Use `queries` with custom QL packs instead
- **logging**: Not a valid config key
- **severity-filters**: Not a valid config key
- **ci-integration**: Not a valid config key
- **javascript/python**: Language-specific config not supported
- **queries-advanced**: Not a valid config key
- **sarif-post-processing**: Not a valid config key
- **performance**: Not a valid config key

## Language Configuration

Languages are specified in the workflow file (`.github/workflows/*.yml`),
NOT in the config file.

**Example workflow configuration:**

```yaml
jobs:
  analyze:
    strategy:
      matrix:
        language: [javascript, python]
```

## Query Suites

### Security and Quality Suite (Recommended)

Our configuration uses the `security-and-quality` suite for comprehensive
coverage:

```yaml
queries:
  - uses: security-and-quality
```

This suite includes:

- Security vulnerabilities (SQL injection, XSS, etc.)
- Code quality issues
- Best practice violations
- Common coding errors

### Custom Queries

To add custom queries, create a query pack:

```yaml
queries:
  - uses: security-and-quality
  - uses: ./.github/codeql-queries  # Custom query pack
```

**Custom query pack structure:**

```text
.github/codeql-queries/
├── qlpack.yml
└── queries/
    ├── custom-security.ql
    └── custom-quality.ql
```

## Path Configuration

### Included Paths

Only analyze source code directories:

```yaml
paths:
  - src
  - lib
  - app
  - packages
```

### Excluded Paths

Exclude dependencies, build artifacts, and test files to improve
performance and reduce false positives:

```yaml
paths-ignore:
  - node_modules       # Dependencies
  - dist               # Build output
  - build              # Build artifacts
  - coverage           # Coverage reports
  - "**/*.test.js"     # Test files
  - "**/test/**"       # Test directories
```

**Common exclusions:**

| Pattern                   | Purpose                     |
| ------------------------- | --------------------------- |
| `node_modules`, `vendor`  | Package dependencies        |
| `dist`, `build`, `.next`  | Build artifacts             |
| `venv`, `.venv`, `env`    | Python virtual environments |
| `__pycache__`             | Python bytecode cache       |
| `coverage`                | Code coverage reports       |
| `**/*.test.js`            | Test files                  |
| `**/test/**`              | Test directories            |
| `.github/workflows`       | CI/CD configuration         |

## Severity Filtering

Severity filtering is handled in the workflow file or via GitHub UI,
not in the config file.

### Workflow-Based Filtering

Fail builds on specific severities:

```yaml
- name: Check for critical issues
  run: |
    if grep -q '"level": "error"' results.sarif; then
      echo "Critical issues found"
      exit 1
    fi
```

### Repository Settings

Configure security alert thresholds in:

- Settings → Security & analysis → Code scanning alerts
- Set minimum severity for notifications
- Configure auto-dismiss rules

## CI/CD Integration

### Workflow Setup

1. **Place config file**: `.github/codeql-config.yml`

1. **Reference in workflow**:

```yaml
- name: Initialize CodeQL
  uses: github/codeql-action/init@v3
  with:
    config-file: ./.github/codeql-config.yml
    languages: ${{ matrix.language }}
```

1. **Complete workflow example**:

```yaml
name: "CodeQL"

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]
  schedule:
    - cron: '0 0 * * 0'  # Weekly scan

jobs:
  analyze:
    name: Analyze
    runs-on: ubuntu-latest
    permissions:
      security-events: write
      actions: read
      contents: read

    strategy:
      fail-fast: false
      matrix:
        language: [javascript, python]

    steps:
      - name: Checkout repository
        uses: actions/checkout@v4

      - name: Initialize CodeQL
        uses: github/codeql-action/init@v3
        with:
          config-file: ./.github/codeql-config.yml
          languages: ${{ matrix.language }}

      - name: Perform CodeQL Analysis
        uses: github/codeql-action/analyze@v3
```

## Best Practices

### Regular Maintenance

- **Review alerts**: Check security alerts weekly
- **Update query suites**: Update quarterly
- **Monitor false positives**: Adjust paths as needed
- **Keep actions updated**: Use latest CodeQL action versions

### Performance Optimization

1. **Exclude unnecessary paths**: Reduce analysis time
2. **Use targeted query suites**: Balance coverage vs. speed
3. **Schedule deep scans**: Run comprehensive scans weekly
4. **Cache dependencies**: Speed up workflow execution

### Security Response

Recommended response times by severity:

| Severity | Response Time | Action                      |
| -------- | ------------- | --------------------------- |
| Critical | 24 hours      | Immediate fix and deploy    |
| High     | 1 week        | Priority fix in next sprint |
| Medium   | 2 weeks       | Regular sprint planning     |
| Low      | Maintenance   | Address during refactoring  |

## Troubleshooting

### Common Issues

**Issue**: CodeQL not finding any code

- **Solution**: Check `paths` configuration includes source directories

**Issue**: Too many false positives

- **Solution**: Refine `paths-ignore` to exclude test files and fixtures

**Issue**: Analysis takes too long

- **Solution**: Exclude more paths, use targeted query suites

**Issue**: Invalid configuration error

- **Solution**: Verify only valid keys are used (see reference above)

## References

- [CodeQL Documentation](https://docs.github.com/en/code-security/code-scanning)
- [Advanced Setup Guide](https://docs.github.com/en/code-security/code-scanning/creating-an-advanced-setup-for-code-scanning)
- [Query Suite Reference](https://docs.github.com/en/code-security/code-scanning/managing-your-code-scanning-configuration)
- [SARIF Format Specification](https://docs.oasis-open.org/sarif/sarif/v2.1.0)

## Security Escalation

For critical security findings:

1. **Assess impact**: Determine scope of vulnerability
2. **Contain threat**: Deploy temporary mitigations
3. **Develop fix**: Create and test patch
4. **Deploy urgently**: Follow expedited release process
5. **Document incident**: Record in security log
6. **Post-mortem**: Review and improve processes
