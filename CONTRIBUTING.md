# Contributing Guide

## How to Contribute

We welcome contributions from the AI engineering community. This guide explains how to add new artifacts, update existing ones, and maintain quality standards.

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
   - A clear purpose statement explaining what problem this solves
   - Complete, production-ready content (no placeholders without TODO markers)
   - Concrete examples alongside every template
   - Version and date metadata
   - Usage instructions with copy-paste ready snippets
   - A table of contents for artifacts > 200 lines

4. **Update the integrated cheatsheet** (`Elite_AI_Engineering_Cheatsheet_Integrated.md`):
   - Add the artifact to the appropriate table in Section 14
   - Add a `📦 Artifact:` callout in the relevant cheatsheet section
   - Update the Quick Reference table at the bottom
   - Update the CHANGELOG.md

5. **Submit a Pull Request** with:
   - Clear description of what the artifact adds
   - Which cheatsheet section(s) it relates to
   - Any breaking changes to existing schemas

### Updating an Existing Artifact

1. Update the version number (follow semver: MAJOR.MINOR.PATCH)
2. Update the "Last Updated" date in the artifact header
3. Add a changelog entry describing what changed
4. If changing a schema (audit log, golden dataset, etc.), bump MINOR or MAJOR
5. Update CHANGELOG.md

### Version Rules

| Change Type | Version Bump | Example |
|-------------|-------------|---------|
| Typo fix, formatting | Patch (1.0.0 → 1.0.1) | Fixed table alignment |
| New content, new section | Minor (1.0.0 → 1.1.0) | Added new test case category |
| Schema change, breaking restructure | Major (1.0.0 → 2.0.0) | Changed audit log schema fields |

## Quality Standards

### All Artifacts Must:

- [ ] Be immediately usable (copy-paste ready, no "fill in later" without clear TODOs)
- [ ] Include concrete examples alongside templates
- [ ] Have clear, measurable thresholds (no vague language like "should be good")
- [ ] Follow the standard header format with Purpose, Usage, Version
- [ ] Be reviewed by at least one other team member before merge
- [ ] Not contain any secrets, credentials, or PII
- [ ] Include a table of contents if > 200 lines
- [ ] Reference related artifacts with relative links

### Code Must:

- [ ] Include type hints for all function signatures
- [ ] Include docstrings with usage examples
- [ ] Pass `ruff check` and `ruff format`
- [ ] Include proper error handling with informative messages
- [ ] Have configurable defaults (no hardcoded business values)
- [ ] Include logging at appropriate levels
- [ ] Not import anything not in requirements.txt

### Schemas Must:

- [ ] Be valid JSON Schema (draft-07 or later)
- [ ] Include `description` for every field
- [ ] Include `type` for every field
- [ ] Use `required` arrays where appropriate
- [ ] Include example values in descriptions

## Directory Structure

```
ai-engineering-artifacts/
├── .github/
│   ├── workflows/           # CI/CD pipelines
│   └── dependabot.yml       # Dependency updates
├── config/
│   ├── grafana/             # Dashboard JSON definitions
│   ├── prometheus/          # Alert rules
│   └── otel/                # OpenTelemetry config
├── examples/
│   ├── langgraph-agent/     # Agent skeleton
│   ├── feature-flags/       # Feature flag system
│   └── compliance-mapping.md # Regulatory mapping
├── k8s/                     # Kubernetes manifests
├── scripts/
│   ├── evaluate.py          # Golden set eval harness
│   ├── redteam_runner.py    # Red-team test runner
│   └── cost_tracker.py      # Cost calculation module
├── security/
│   └── pii_redactor.py      # PII detection/redaction
├── 01-prompt-contract/      # Core artifact directories
├── 02-red-team-prompts/     # ...
├── ...
├── Elite_AI_Engineering_Cheatsheet_Integrated.md  # Main hub
├── README.md                # Project overview
├── ARCHITECTURE.md          # System architecture
├── SECURITY.md              # Security policy
├── CHANGELOG.md             # Version history
├── CONTRIBUTING.md          # This file
├── LICENSE                  # MIT License
├── Makefile                 # Common commands
└── .gitignore               # Git ignore rules
```

## Code of Conduct

- **Be respectful** and constructive in all interactions
- **Focus on quality** — what is best for production systems and the team
- **Assume good intent** — ask questions before assuming mistakes
- **Provide specific feedback** — "this threshold should be 0.90 because X" not "this is wrong"
- **Test before submitting** — run `make test` and `make lint` before pushing
- **Document decisions** — if you change a threshold or approach, explain why

## Getting Help

- **Questions about an artifact:** Open a GitHub Discussion
- **Bug in an artifact:** Open a GitHub Issue
- **Security concern:** See SECURITY.md (do not open public issues)
- **Architecture decision:** Tag `@ai-platform-team` in your PR

## Recognition

All contributors are recognized in the CHANGELOG.md. Significant contributions (new artifact categories, major schema additions) are called out in release notes.
