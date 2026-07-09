# Contributing Guide

## How to Contribute

### Adding a New Artifact

1. **Create a numbered directory** following the existing pattern:
   ```
   NN-artifact-name/
   └── artifact_name.md
   ```

2. **Use the standard artifact header:**
   ```markdown
   # Artifact Name
   
   > **Purpose:** One-line description.  
   > **Usage:** How to use this artifact.  
   > **Version:** 1.0.0 | Last Updated: YYYY-MM-DD
   ```

3. **Include:**
   - A clear purpose statement
   - Complete, production-ready content
   - Examples alongside templates
   - Version and date metadata
   - Usage instructions

4. **Update the integrated cheatsheet** (`Elite_AI_Engineering_Cheatsheet_Integrated.md`):
   - Add the artifact to the appropriate table
   - Add a `📦 Artifact:` callout in the relevant section
   - Update the Quick Reference table

5. **Submit a Pull Request** with a clear description of what the artifact adds.

### Updating an Existing Artifact

1. Update the version number (follow semver: MAJOR.MINOR.PATCH)
2. Update the "Last Updated" date
3. Add a changelog entry in the artifact file
4. Update CHANGELOG.md

### Version Rules

| Change Type | Version Bump | Example |
|-------------|-------------|---------|
| Typo fix, formatting | Patch (1.0.0 → 1.0.1) | Fixed table alignment |
| New content, new section | Minor (1.0.0 → 1.1.0) | Added new test case category |
| Schema change, breaking restructure | Major (1.0.0 → 2.0.0) | Changed audit log schema |

## Quality Standards

### All Artifacts Must:

- [ ] Be immediately usable (copy-paste ready)
- [ ] Include examples alongside templates
- [ ] Have clear, measurable thresholds (no vague language)
- [ ] Follow the standard header format
- [ ] Be reviewed by at least one other team member
- [ ] Not contain any secrets, credentials, or PII

### Code Must:

- [ ] Include type hints
- [ ] Include docstrings
- [ ] Pass `ruff check` and `ruff format`
- [ ] Include error handling
- [ ] Have configurable defaults (no hardcoded business values)

## Directory Structure

```
ai-engineering-artifacts/
├── .github/workflows/     # CI/CD pipelines
├── config/                 # Grafana, Prometheus, OTEL configs
├── k8s/                    # Kubernetes manifests
├── scripts/                # Eval harness, runners, utilities
├── security/               # Security modules
├── examples/               # Advanced examples (LangGraph, etc.)
├── NN-artifact-name/       # Individual artifact directories
├── Elite_AI_Engineering_Cheatsheet_Integrated.md  # Main hub
├── README.md               # Project overview
├── ARCHITECTURE.md         # System architecture
├── SECURITY.md             # Security policy
├── CHANGELOG.md            # Version history
├── CONTRIBUTING.md         # This file
├── Makefile                # Common commands
└── .gitignore              # Git ignore rules
```

## Code of Conduct

- Be respectful and constructive
- Focus on what is best for the team and the production systems
- Assume good intent
- Provide specific, actionable feedback
