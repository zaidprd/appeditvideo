# Security

Report suspected vulnerabilities privately to the repository maintainer, using GitHub private vulnerability reporting if enabled. Do not publish credentials or private footage in issues.

Keep API keys in local environment variables or .env, and OAuth credentials in .youtube/. Rotate any exposed credentials. Ignore rules do not remove secrets from Git history.

Dependency audits run in GitHub Actions. Passing checks do not constitute a complete security audit. Review third-party media licenses separately.
