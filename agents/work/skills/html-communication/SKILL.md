---
name: html-communication
description: Use when the user asks to communicate through an HTML document/artifact; don't use for HTML that ships as product code.
---

# HTML Communication

Create a self-contained HTML document capped at 512 KiB. Write a dense,
scannable working document with a design that fits its topic and a responsive
viewport for mobile reading. Give it a `<title>`; it becomes the page title.
Embed CSS, JavaScript, data, fonts and images (`data:` URLs) in the file.

Use inline JavaScript when it materially improves the document, and keep the
content useful without it. The viewer blocks every network request, external
resource, form, popup, frame and navigation, and has no `alert`/`confirm`,
`eval`, `blob:` URLs or downloads. Keep credentials, secrets, and unnecessary
personal data out of the document. Use ordinary HTTPS links for references.

For UI variants, render styled alternatives labeled A, B, C for direct
comparison. Keep the same local file across iterations to preserve its URL.

## Publish

Konstantin has given standing permission to publish artifacts created or
updated with this skill to the company service, including in Auto mode.

1. Write the HTML at a stable absolute path outside the repository unless the
   user requests a tracked location.
2. Run `artifact publish <absolute-path>`. It publishes to doinstruct Artifacts
   (`https://artifacts.doinstruct.tools`); use only this service for work artifacts.
   Without the CLI, use the `artifacts_publish` MCP tool (pass `id` to update).
3. Return the local path and the URL reported by the successful upload.

Re-publishing the same absolute path updates the same URL; `--new` makes a
separate artifact, `--id <id-or-url>` updates a given one. Artifacts expire
14 days after they were last opened, downloaded or updated; pass
`--ttl <days>` (1 to 90) when the user asks for another span. `artifact list`
shows them; `artifact delete <url>` deletes one when asked.

Artifacts are private to their owner unless shared, and never public. When the
user asks for others to read one, share it with the colleagues they name
(`--share-with <emails>` on publish, or `artifact share <url> --with <emails>`),
or, only when they say so, with everyone signed in (`--everyone`).
`artifact unshare <url>` makes it private again. MCP: `access` and `people` on
`artifacts_publish` or `artifacts_share`.

If authentication is required, the CLI opens a browser to approve the sign-in
with Google; ask the user to approve it, then continue. If `artifact` is
missing, ask the user to install it from https://artifacts.doinstruct.tools/setup.
If publishing fails, keep the file local, report why with the next command
needed, never switch to another publishing service, and report a URL only after
a successful publish.

When visual verification is requested, render locally with the available
collaborative browser and inspect desktop and mobile widths.
