# Case Study: Moffatt v. Air Canada (2024 BCCRT 149)

**Ethics area:** misinformation and accountability
**Status:** decided on 14 February 2024 by the British Columbia Civil Resolution Tribunal (Member Christopher C. Rivers)

## 1. What happened (documented facts)
- In November 2022, after his grandmother died, Jake Moffatt asked the chatbot on Air Canada's website about bereavement fares.
- The chatbot said he could claim the reduced fare after booking, within 90 days of the ticket being issued.
- The airline's own bereavement page, linked in that answer, said the fare could not be claimed retroactively.
- He booked, then asked for the refund. Air Canada refused. In February 2023 a representative admitted the chatbot had used "misleading words".

## 2. Legal ruling
- Air Canada argued that it was not liable for what the chatbot said, and suggested the chatbot was responsible for its own actions. It also pointed to the correct webpage and to its tariff terms.
- The tribunal held Air Canada liable for **negligent misrepresentation**. The airline owed a duty of care and had not taken reasonable care to keep the chatbot accurate.
- A customer had no reason to know that one part of the website was accurate and another was not.
- **Award: C$812.02** (C$650.88 damages, C$36.14 interest, C$125 tribunal fees).

## 3. Impact
**On the customer (documented):** he paid more than he expected and had to pursue the refund through correspondence and a tribunal claim.

**On organizations (our analysis):**
- A business cannot assume that a chatbot's mistakes are separate from its own.
- Linking to the correct policy is not enough if the chatbot says something different.
- The amount was small, but the case was widely reported, so reputation is also at risk.
- This is a small-claims tribunal decision. It is a useful warning, not a binding rule everywhere.

## 4. Possible technical causes (our analysis, not findings)
The tribunal had no evidence about how the chatbot worked. It is **not established** that it used a large language model or RAG, or that this was an LLM hallucination. Failures that can produce this kind of answer include:
- outdated or conflicting policy content;
- the wrong or an incomplete policy passage being used;
- an answer not checked against the source policy;
- no refusal or human handover when unsure;
- too little testing of policy questions.

## 5. How a RAG system could reduce the risk (our analysis)
- Answer only from the current approved policy, and show the source.
- Refuse or hand over to a human when the evidence is missing.
- Test eligibility, deadline and refund questions after every policy or model change.

**A parallel from our PoC:** asked about the introductory period, which the handbook never specifies, the baseline answered "90 calendar days" in all 5 repeat runs, even though the prompt said to answer only from context. The improved pipeline refused in all 5, without retrieving the relevant passage. A prompt instruction alone is therefore not a safeguard, and our result does not show general reliability.

## 6. Conclusion
The organization that puts a chatbot in front of customers is responsible for what customers are told. Accuracy needs engineering checks, testing and human support.
