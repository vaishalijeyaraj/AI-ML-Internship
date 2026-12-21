# Responsible AI Summary

**Responsible AI** means building and running AI systems so that they are fair, protect people's data, are open about what they are, and have someone accountable when they fail.

The Air Canada case illustrates **misinformation and accountability**. Bias and privacy are additional risks; the case does not establish either. The examples below are illustrative scenarios, not descriptions of Linkific systems.

## 1. Fairness and bias
- **Risk:** biased or incomplete data, retrieval or outputs can disadvantage some users.
- **Example:** an HR assistant answers well about full-time staff but poorly about part-time or temporary staff because the documents cover them less.
- **Safeguards:** check document coverage, test the same questions across user groups and phrasings, compare the results, and have a person review decisions that affect people.
- **Our PoC:** bias was **not tested**.

## 2. Privacy and security
- **Risk:** personal data in questions, documents or logs can be exposed or used without permission.
- **Example:** an employee types a medical detail into a leave question, and it is stored in logs or sent to a model provider.
- **Safeguards:** collect only what is needed, remove personal data before logging, restrict access, set retention limits, and check the model provider's data terms. Treat instructions inside documents as untrusted (prompt injection).
- **Our project:** embeddings and reranking run locally, but the question and retrieved passages are sent to Groq. We used a sample handbook.

## 3. Transparency and accountability
- **Risk:** users trust an answer they cannot check, and no one owns the error.
- **Example:** a chatbot states a refund rule with no source and no contact for disputes.
- **Safeguards:** tell users they are talking to AI, show the source passage, name an owner, and keep a correction and complaint process.
- **Lesson from Air Canada:** linking to a correct page did not excuse a wrong chatbot answer.

## 4. Reliability and human oversight
- **Risk:** the system states something unsupported (hallucination) or misses the relevant passage.
- **Example from our PoC:** the baseline answered "90 calendar days" for a length the handbook never specifies.
- **Safeguards:** refuse when evidence is missing, hand over high-stakes questions to a person, and re-test after every change.
- **Our PoC:** the improved pipeline refused that question in 5 repeat runs, but still did not retrieve the relevant passage. This does not show general reliability.

## Principles for developers
1. Test before trusting, and report failures.
2. A prompt instruction is not a safeguard by itself.
3. Use the least personal data possible.
4. Keep a human responsible for important outcomes.
