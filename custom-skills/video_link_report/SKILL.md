# Turn a video link into a detailed report

## Queue the work before downloading

- Treat a bare video link from the user as the full request under the standing download, ASR, and report workflow agreed on 2026-12-12, and do not ask the user to restate it.

- Read `~/workspace/tools/video-workflow/README.md` first when it exists, verify it against the workflow code beside it where the two disagree, and reuse the existing downloader and model and the report library the user last directed instead of installing or building anything new.

- Deduplicate the batch by canonical URL and platform video ID, and skip an item whose report is already complete instead of running it again.

- Record each item and its state before work starts, in the report library the user last directed when one exists, using its own documented actions.

- Deliver each finished report as it completes instead of holding finished work until the whole queue ends.

## Prove the download is the right video

- Audit a third party downloader before installing or running it, and treat a user risk override as covering that tool only, never the next one.

- Probe a new or repaired download channel with one item first, and queue the rest only after that item downloads and its identity checks pass.

- Verify the downloaded file against the request with the platform video ID where available, a fresh modification time from this run, and a matching title or duration.

- Stop the item on a failed or unverifiable download, and never substitute the newest, oldest, or any pre-existing video file from a shared download folder.

- Stop the whole batch after the probe shows the channel itself is broken, such as repeated timeouts on every item from one platform, instead of retrying each queued item through the same failure.

- Report a blocked batch once with the exact failure and the real unblock options, such as a public transcript, an audited cookie free route, or a file from the user, and leave those items marked blocked rather than complete. Offer a fresh login export only when the cookie free route has actually broken and the user directs it.

- Follow the user's current instruction on login cookies, and confirm which one stands when an older instruction conflicts. Stored cookies were deleted at the user's direction once the cookie free route worked, so do not ask for a fresh export while that route holds.

- Store kept cookies with owner only permissions, never repeat their values in chat, files, or reports, and when the platform returns a blocked or expired login, check for an audited cookie free or public route before asking for a fresh export, and never retry with the same cookies.

## Transcribe without losing the run

- Follow the shipped Transcribe Recordings skill for the transcription step itself, so long audio runs in bounded chunks from the start and an interruption, restart, or OOM resumes from checkpoints instead of starting over.

- Point the transcriber at the local model directory when a model is already installed, because a bare model name can trigger a fresh download and fail on the network.

- Run one transcription at a time on a CPU only or memory tight machine until memory use is measured.

- Detect the language automatically unless the user or the source establishes it, so an English interview is not forced through a Chinese setting or the reverse.

- Verify the transcript covers the recording by checking its span against the duration and reading the start, middle, and end before writing the report.

## Write the report the user asked for

- Structure the report as video information, a one sentence summary, a complete walkthrough in time order, a full knowledge point list, reproducible steps where the video shows a procedure, and caveats and pitfalls.

- Capture every knowledge point the video actually presents, including tool names, commands, parameters, numbers, and the reasoning behind each step, instead of compressing it into a short summary.

- Separate what the video claims from what is verified, and flag exaggerated, sales driven, or unsourced claims in their own section rather than repeating them as fact.

- List ASR corrections and uncertain names, terms, and numbers at the end, and mark any reading that context alone supplied as uncertain.

- State the source provenance at the top of the report and in the delivery message, whether local ASR, a public transcript, or no complete transcript at all, and in the last case name the actual sources and label the result expanded notes from them rather than the speaker's complete content.

- Expand every lecture or section of a series from the material available, covering its thesis, reasoning, experiments or examples with how they ran and what they showed, and its conclusions, instead of reducing a full lecture to its core viewpoint.

- Audit the depth of each lecture or section before filing, and treat a lone short paragraph for a full lecture as unfinished work that needs more public material or an explicit insufficient source flag on that section.

- Mark in each section what came from the source skeleton and what is public material expansion or inference, flag disputed evidence, and never invent speaker wording or data to fill a thin section.

- Cross check a public transcript against a second source where one exists, label guest or author claims as unverified, and ask before switching a whole blocked batch to that route when the user has not already chosen it.

- Send the user the report itself with a one sentence conclusion once it is filed and proven to open, with its plain and timestamped transcripts where they exist and a source note where they do not.

## Extract knowledge notes in the shape the user named

- Treat a request for knowledge notes from the report library as a different deliverable from a report, and do not concatenate, copy, or lightly reword report language into it.

- Extract the points by domain across the whole corpus instead of walking report by report, and merge duplicates that several reports repeat into one point.

- Write each point in your own plain natural language as a short title plus two or three sentences of explanation, keeping the source and any unverified flag with the point.

- Keep the default note concise, as a list, and expand into a deeper explained version only when the user asks for that depth, because over elaboration was sent back as too cumbersome.

- Check the finished note against the corpus count you actually covered, and state that coverage plainly when some reports were not included.

## File it where the user last directed and prove it opens

- File the report with its plain and timestamped transcripts where they exist, or a source note where they do not, and update the library entry and queue state to match reality.

- Follow the user's latest filing direction even when an older library is easier to update, and leave a superseded library untouched, including its features, once the user says only the new one gets updates.

- Read the stored report back after filing and confirm the body is readable text in the right language, not encoded or mojibake, because a correct title and count in a list can hide a broken body.

- Open the filed report's detail view, not only the library list, before telling the user it is ready, and fix the storage path for every affected report when one body is broken, not only the one the user opened.

- Verify a rebuilt public or static library against its sources before publishing, checking the report count and that embedded full text matches the source reports.

- Say a public link is updated only after the publish result confirms the current build is the published one. When approval is still pending, say the old version is still live and name the approval as the blocker instead of reporting the update as done.

- Distinguish the built in report count from the published link count in every status message, including a side answer about other work, so a built but unpublished addition is never reported as already updated for readers.

- Verify the live published count in the same turn before stating it or sending any correction about it, and hold the message while that check is still running, because a provisional correction sent before the check settled had to be corrected again seconds later.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Use an existing official transcript or captions when they meet the request, and spend the local transcription time only where no usable text exists.

- Offer a one minute chapter card or other extra format only as an option, and do not make it a fixed part of the workflow until the user chooses it.
