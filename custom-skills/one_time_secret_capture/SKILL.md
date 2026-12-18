# Keep a show once secret from being lost

## Agree who captures the value first

- Ask who will use the secret and where its value will live before you create any show once secret.

- Choose one capture mode with the user before creation. In user store mode the user copies the value into their approved secure store. In Muse use mode the browser returns the value once in its internal handoff and you save it in a restricted local file for the work the user authorised.

- Get explicit confirmation of Muse use mode before creation, and name what you will save, where in general terms, and what you will never do with it, such as putting it in chat, memory, a skill, or a repository.

- Confirm the user is present and ready for the chosen capture step before you create the secret.

- Name the secret purpose, scope, usage boundary, and expiry with the user before you create it.

- Create no secret while the save step is shelved or while the chosen store is unavailable.

## Capture a Muse use secret without exposing it

- Tell the browser task before creation to return the full value once in its handoff for saving, and to report only the name, masked form, and status anywhere else.

- Save the value at once in a file outside any repository or shared folder, with owner only permissions, and verify those permissions before you report it saved.

- Verify the secret with a harmless test call inside the authorised scope before you count it usable.

- Report a saved but unverified secret as exactly that when a test times out or its approval expires. A failed test does not mean the value was lost, and a retry needs no new secret.

- Report only the secret name, masked suffix, store type, and test result to the user.

## Stop when a secret appears without a plan

- Stop on the creation screen when a service shows a show once value during onboarding or verification without you asking for it.

- Treat a masked onboarding display or a progress step marked done as no proof a usable secret exists. Check the secret list before you decide whether one was created.

- Keep the screen open and agree the capture mode before you move to the next step when a full value is showing.

- Confirm the user store entry exists with the user, or confirm your restricted file and test result yourself, before you close the page or start the next task.

## Treat an unconfirmed secret as lost

- Treat a secret as lost when neither a user confirmation nor a saved and tested Muse use file proves the value was captured, even when the service still lists its name.

- Revoke a lost secret and create a replacement only after the capture mode is agreed again and the store is ready.

- Never put the full value in chat, memory, a skill, a repository, or a log. The only file that may hold it is the restricted store file the user approved in Muse use mode.

- Record only the name, scope, expiry, store location in general terms, and test result in memory or the task record.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask the user to create the secret on their own device when neither capture mode can be completed in the same step.

- Ask the user to create the secret again only after the capture mode is agreed again and the store is ready in the same step.
