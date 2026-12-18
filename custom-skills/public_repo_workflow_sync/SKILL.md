# Sync workflows to a public repository

## Preflight access before staging a push

- Confirm the owner, repository name, visibility, and branch the user means, and check the signed in identity against that owner before preparing files.

- Verify the repository exists and the connected app is selected for it, because a connected account alone proves neither repository access nor permission to create a repository.

- Give the user any creation or repository selection step only they can do before asking them to approve a push, with the exact choices to make, then resume with the same staged file set when they return.

- Inventory the exact files to publish and keep local only files, secret stores, logs, and working data outside that set from the start.

## Scan for privacy and stale instructions

- Scan every staged file name and body for API keys, tokens, passwords, cookies, email addresses, home addresses, account identifiers, and private local paths before any push to a public repository.

- Report scan hits by file and type only, never by value, and remove or replace the hit so scripts read secrets from a local store outside the repository.

- Read the staged READMEs, comments, and config defaults against the user's latest instructions, and fix any stale policy or superseded workflow in both the source and the staged copy before pushing.

- Add guardrails the repository can keep, such as ignore rules for secret and cookie file patterns and a pre-push scan, and test them on a clean set and a planted fake secret without printing the fake value.

- Treat a clean scan as one check rather than proof, and still read the staged text yourself for private context a pattern scan cannot see.

## Push the approved set and verify the remote

- Show the user the exact file list and scan result, and push only the set they approved, asking again when the set changes after approval.

- Inspect the remote state before retrying an uncertain push, because the first attempt may already have landed.

- Read the remote tree and the changed files back after pushing, and confirm the names, count, and text match the approved set with no sensitive or stale content.

- Report the repository link and what was verified, and name any guardrail or correction still waiting on the user's approval instead of describing it as already published.

## Available connectors

- [GitHub](/opt/hatch/connectors/github/CONNECTOR.md) for checking repository access and reading or pushing the approved files.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Use a private repository or a local archive when the user does not need the workflows public, instead of relying on scanning alone.

- Publish a redacted example config with placeholder names when a workflow needs a config shape, and keep the real values only in the local store.
