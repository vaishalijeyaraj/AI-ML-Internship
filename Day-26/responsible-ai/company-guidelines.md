# Responsible AI Guidelines for Linkific (Proposed Draft)

**Status:** proposed by an intern for discussion. It does not describe Linkific's existing systems or policies.
**Applies to:** developers and teams building or deploying AI features.
**Wording:** **must** is required before release; **should** is expected unless the reason for skipping it is recorded.

## 1. Fairness and bias
- Teams must identify who could be affected and disadvantaged by the feature.
- Teams must test comparable questions or cases across relevant user groups and record differences.
- Teams should check that the source data covers those groups.

## 2. Privacy and data protection
- Teams must collect and send only the data the task needs.
- Personal data must be removed from logs and test files.
- Teams must record which data goes to external model providers, check their data terms, and set a retention period.

## 3. Security, safety and prompt injection
- User input, documents and model output must be treated as untrusted.
- API keys must never be committed to a repository.
- AI tools and agents must have only the permissions they need; irreversible actions require human approval.
- Teams must test prompt injection and harmful requests.

## 4. Transparency and explainability
- Users must be told when they are interacting with AI.
- Answers from documents should show the source passage.
- Known limitations must be documented.

## 5. Accuracy and reliability
- Factual answers must be grounded in approved, current sources.
- The system must refuse or escalate when evidence is missing. A prompt instruction alone is not enough evidence that it will.
- Each feature must have a fixed test set, including unanswerable questions, with pass criteria agreed before testing.

## 6. Human oversight and accountability
- Every feature must have a named owner.
- Important decisions about money, employment, eligibility, health or legal rights must have human review.
- Users must have a way to reach a person and challenge an answer.

## 7. Testing, monitoring and incident reporting
- Tests must be re-run after model, prompt, data or retrieval changes.
- Teams should review errors, refusals and complaints regularly.
- For a harmful or seriously wrong output: report it to the owner, contain it (disable the feature if needed), inform affected users, fix the cause and add a test for it.

## 8. Governance and continuous improvement
- A designated reviewer, other than the developer, must approve releases.
- Exceptions must be written down with an owner and an end date.
- These guidelines should be reviewed every six months and after any serious incident.

## Release checklist
- [ ] Owner and reviewer named
- [ ] Affected users and fairness tests recorded
- [ ] Data flow, provider terms and retention recorded
- [ ] Security and prompt-injection tests passed
- [ ] AI disclosure, sources and limitations in place
- [ ] Test set passed, including unanswerable questions
- [ ] Human escalation and incident contact working
