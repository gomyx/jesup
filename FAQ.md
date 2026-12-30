# qikub FAQ

Frequently asked questions about qikub, the TypeScript helper for etag count on checksums and digests, with short direct answers.

**Does qikub modify my files?**

No. It reads input and prints a report; with a fix flag it writes a new file next to the input.

**Is the output stable between runs?**

Yes. Findings are sorted, so identical input gives identical output, which keeps CI diffs clean.

**Which TypeScript versions are supported?**

Current releases are tested on the versions listed in the usage guide.

**How large can the input be?**

It processes one digest at a time where the format allows, so memory stays roughly flat.

**Why only etag count?**

Doing one job keeps the code small enough to read in one sitting and easy to audit.

