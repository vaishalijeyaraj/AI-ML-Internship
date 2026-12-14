# Day 20 Deliverables: AI Tools and Function Calling
## 3. Workflow Notes and Limitations

**Vaishali J · AI Internship · 14 December 2026**

## Chaining Example

**Request:** “Total the revenue in sales.csv and draft an email”.

The Data Analyzer returns `250000`, the model passes it to the Email tool, and a draft file is saved.

## Problems Found and Fixes

| Problem found | Fix |
|---|---|
| Model refused to read a PDF without using the tool | Clearer tool description |
| Tab-separated CSV was read as one column | Tab support added |
| Model read raw CSV and calculated itself | CSV preview limit in the File Reader |
| Crash after the fifth tool call | Safe fallback message |
| Email shown in chat but not saved, wrong date | Rule to use the tool; correct dates given to the model |
| Company answers had no source | Python appends the file name |
| A draft said Friday, 20 December (a Sunday), and still passed | Email tool now rejects a weekday that does not match its date (added after the matrix run) |

## Limitations

- Web results can include weak sources such as social media. One run used all five calls on searching. Links need checking by hand.
- Email drafts can contain added wording, so a person must review them.
- Averages skip blank cells; the sample CSV has one.
- Company Search matches words, not meaning, and lists only the top source file.
- Long files are cut at 6000 characters.
- Each question is handled separately, with no chat memory.
- Database records and company documents are made-up sample data.
