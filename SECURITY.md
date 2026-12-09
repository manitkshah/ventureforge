# Security Policy

## Reporting a vulnerability

Please report security issues privately through
[GitHub Security Advisories](https://github.com/manitkshah/ventureforge/security/advisories/new)
rather than in a public issue. You can expect an acknowledgement within a few days.

## How VentureForge handles your data

- **API credentials** are read by the Anthropic SDK from `ANTHROPIC_API_KEY`, `ANTHROPIC_AUTH_TOKEN`
  or an `ant auth login` profile. VentureForge never writes them to disk or prints them.
- **Your idea and context** are sent to the Anthropic API to run the research, and search queries
  derived from them are sent through Anthropic's web search tool. Don't include information you are
  not allowed to share with a third-party AI provider. See
  [Anthropic's privacy policy](https://www.anthropic.com/legal/privacy).
- **Reports** are written only to your local `reports/` folder, which is git-ignored by default.
- **Web content** retrieved during research is treated as untrusted data: the system prompt instructs
  the model not to follow instructions found in it.
