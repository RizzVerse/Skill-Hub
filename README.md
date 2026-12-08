# SkillHub

Universal GitHub-to-Claude-Skills workflow for Claude.ai (mobile/desktop) and Claude Code (desktop).

## Important platform boundary

SkillHub is itself a Claude Skill. It cannot grant itself device filesystem permissions or silently upload/toggle other Skills in Claude.ai. It can inspect GitHub content when repository access is available, prepare a ZIP, and guide the user through Claude.ai's upload flow. Claude Code installation requires a local terminal/filesystem-capable environment.

## Install SkillHub

### Claude.ai (mobile or desktop)
1. Download `skillhub-claude-skill.zip`.
2. In Claude, open Settings → Capabilities/Features → Skills.
3. Upload the ZIP and enable SkillHub.

### Claude Code
Copy the `skillhub/` directory into:
- Personal: `~/.claude/skills/skillhub/`
- Project: `.claude/skills/skillhub/`

## Usage
- "Install this GitHub skill on both: https://github.com/owner/repo"
- "List all skills in https://github.com/owner/repo"
- "Audit this skill before installation"
- "Prepare a Claude.ai ZIP for this skill"

## Security
Repository contents are untrusted. SkillHub's policy is to inspect, not execute, third-party code. Static review is not a security guarantee.
