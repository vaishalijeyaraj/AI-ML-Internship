# Demo Practice Checklist

**Day 29 \| Multi-Agent Research Assistant**

## Setup

-   [ ] Confirm the latest Day-29 application files are in the correct
    project folder.
-   [ ] Confirm the required, rotated API keys are present in both local
    `.env` files. Do not show or share the keys.
-   [ ] Start the RAG API on port 8000.
-   [ ] Start the research service on port 8001.
-   [ ] Open `http://localhost:8001/` and confirm the page loads.
-   [ ] Confirm the handbook is listed in Knowledge Documents.
-   [ ] Remove `sample-knowledge-document.txt` if it is not needed for
    the mentor demonstration.
-   [ ] Make sure no `.env` file, API key, personal notification or
    unrelated window is visible.

## Live handbook demonstration

-   [ ] Explain that the Coordinator chooses the source scope; do not
    claim every question uses both documents and web.
-   [ ] Ask: **"According to our handbook, what is the vacation waiting
    period?"**
-   [ ] Expected answer from the tested handbook: **"90 calendar
    days."**
-   [ ] Point out the five agent stages as they actually start and
    finish.
-   [ ] Open the cited source and show the relevant evidence passage.
-   [ ] Explain that **"Approved by automated checks"** is not the same
    as human verification.
-   [ ] Download the full result as a backup.

## Saved comparison demonstration

-   [ ] Keep the saved comparison JSON available locally.
-   [ ] Open it using **Open saved result** after explaining that it is
    an earlier run.
-   [ ] Explain the 10-year comparison issue: the cited university staff
    policy was not representative of US private industry.
-   [ ] Do not present the saved comparison as a new live run.

## Technical explanation

-   [ ] Explain why the project uses two FastAPI services and why the
    existing RAG API was reused.
-   [ ] Explain the upload path: browser → research service → RAG API →
    text extraction, chunking and embeddings → ChromaDB.
-   [ ] Explain the five agents and the Critic's revision routing.
-   [ ] State accurately that 155 Day-24 tests and 9 Day-29 tests passed
    on my laptop.
-   [ ] Mention the known limitations: rate limits, contradictions
    between claims, source reliability and in-memory jobs.

## Before presenting or recording

-   [ ] Turn off notifications and close unused windows.
-   [ ] Set browser zoom so the text is readable.
-   [ ] Test the microphone and screen recording.
-   [ ] Keep the saved comparison and downloaded full result ready as
    fallbacks.

## Rehearsal

-   [ ] Complete one timed rehearsal of 10--15 minutes.
-   [ ] Practise the transition from the live handbook demo to the saved
    comparison.
-   [ ] Practise explaining what to do if a live run is slow or fails:
    clearly label and show the saved result.
-   [ ] Record the demo video and play it back once to check audio,
    screen visibility and completeness.

## Demo success criteria

The mentor should see a document being used as evidence, the five-agent
workflow completing, a sourced report being produced, and an honest
explanation of the system's limitations.
