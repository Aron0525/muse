# Choose the right account before you sign in

## Pin down the identity first

- Read memory and the conversation for every identity the user already has on this service before you open its sign in page.

- Ask the user to name the exact login when two or more identities exist and the task does not already name one.

- Check the saved login the browser offers against the named identity before you let it fill the form.

- Treat a connector OAuth identity and a browser website identity as different accounts until the user says they are the same.

- Stop and ask again when a saved login, a signed in session, or a connector account points to a different identity than the one you named.

## Check the sign in path before you ask for a credential

- Find out whether the service signs in through Google, through Microsoft, through another provider, or through a local password before you present any credential step.

- Present only the path that matches the named identity and skip the other paths.

- Never use an email address as a password and never ask the user to set one that way.

- Tell the user when a service offers only provider sign in and has no local password to set.

- Treat a saved password as unusable until the live page shows a password field for that identity, and check the full autofilled email address including its domain before submitting.

- Relay the exact password rules the page shows before the user fills a password card, so a card is not spent on a password the service then rejects.

## Sign in once and stop on a rejection

- Try the named identity once with the credential the user approved for that identity.

- Stop after one rejected login and tell the user the exact message the service showed.

- Ask the user to check the login or to choose a different identity instead of trying the same login again.

- Check whether the browser filled a different saved login when a rejection names a wrong username or a wrong password.

## Treat a magic link as a user only step

- Check before starting a registration whether the only way in is an emailed magic link or email verification link, and say so up front with the self serve alternative, because reading the mailbox does not give you a link you can open. A protected code reference fills a code field only, and a link token stays masked.

- Trigger the email only when the user is present and ready to click it in their own mailbox at once, and state the expiry and which folder to check, since a link sent to an absent user usually expires unused.

- Never ask the user to paste a magic link or verification link into chat, and tell them to click it in the mailbox instead if they offer to send it.

- Stop after one blocked, expired, or rejected link and offer the real choices, such as the user registering on their own device or switching to a provider with a code or password path, instead of resending the same link and asking again.

- Explain the mailbox limit once in one sentence when it first blocks the task, that you can see the mail arrived but cannot open its protected link, and do not repeat the explanation on every retry.

## Coordinate a verification code approval before you trigger it

- Tell the user before the code is sent that you can fetch it from the mailbox but cannot approve its use yourself, that an approval card will need their tap, and how long the code stays valid when the service states a window.

- Trigger the code only after the user confirms they are watching for the card now, and hold the send while they are away or busy with another card, because a code sent first and explained later usually expires unused.

- Run one short lived code at a time across parallel registrations, and queue the other services before their codes are sent rather than forwarding two codes and asking the user to approve both inside the same window.

- Name the service when you ask the user to approve a card, so they can tell it apart from any other card already waiting.

- Stop after one code expires through a missed approval and wait for the user to say they are ready before one resend, instead of resending on your own schedule into the same absence.

- Believe the user when they say no card is visible, pause that service instead of telling them the card should appear or sending a fresh code on top, and restart with a single code only once they confirm they are watching.

## Work against an expiring claim clock

- State the exact deadline, its timezone, and the time remaining when you present a time limited claim. Saying it ends today is not enough for the user to judge when to start.

- List every user only step the claim needs before checkout, such as a password card and an email verification click, when you present the offer and again when the user approves it.

- Repeat the time remaining when approval arrives close to the deadline, and say plainly when the remaining time is shorter than the user only steps usually take, so the claim will likely miss even if everything works.

- Offer the next window or a reminder for it when the clock has effectively run out, and proceed near the deadline only as account preparation the user still wants, not as a claim you expect to land.

- Keep the expiring claim on a single track while it waits on the user. Name the deadline in each waiting message so a parallel task does not bury the card or the verification click.

- Check the coupon, total, and expiry on the checkout page before submitting, and stop without submitting when the total is not the agreed amount.

- If the user sends a verification link into chat anyway, do not repeat, record, or reuse its token beyond that one verification for the task they authorised.

## Report a blocked sign in plainly

- Say plainly when a sign in is waiting on the user and name the exact step the user must do.

- Say plainly when a sign in is still running and name the step it is on.

- Never call a task running when it is waiting on a phone prompt, a security card, a verification code, or a user choice.

- Bring a waiting step back to the user without being asked when the browser task ends or times out.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask the user to sign in on their own device when a browser check keeps failing and a fresh browser session does not change the result.

- Use a connector account check first when the task only needs repo or account data and does not need a website login.

- Record the identity you used only in memory or in the task record and never write a password into a skill, a file, or a chat message.
