# Team Roles and Git Collaboration

## 1. Proposed team roles

| Role | Primary ownership | Works closely with |
|---|---|---|
| Project Manager / Scrum Master | Sprint coordination, backlog visibility, blockers and ceremonies | Entire team |
| AI/ML Engineer | Claim extraction, verification logic, uncertainty estimation and correction | Retrieval, QA |
| Retrieval Engineer | Search integration, BM25/semantic retrieval, evidence ranking | AI/ML, Backend |
| Backend Developer | API contracts, validation, orchestration and integration | AI/ML, Retrieval, QA |
| QA / Evaluation Engineer | Test cases, integration checks, evaluation dataset and results | Entire team |

These are proposed roles for planning. Actual ownership should be assigned after the team is formed; one person may cover more than one role.

## 2. Git collaboration workflow
1. Keep the agreed stable branch protected.
2. Create a task-focused feature branch from the team's integration branch.
3. Make small commits with meaningful messages.
4. Push the branch and open a pull request linked to the task.
5. Request review from a relevant teammate.
6. Run tests and resolve review comments.
7. Merge after approval and successful checks.

## 3. Branching convention
Suggested branches:
- `feature/claim-extraction`
- `feature/evidence-retrieval`
- `feature/claim-verification`
- `feature/self-correction`
- `feature/api-integration`
- `test/evaluation-suite`

The team should agree whether to use `main` plus feature branches or `main` + `develop` + feature branches. Avoid maintaining extra branches without a clear need.

## 4. Example workflow
```bash
git checkout develop
git pull origin develop
git checkout -b feature/claim-extraction

# implement and test the task
git add .
git commit -m "Implement claim extraction"
git push origin feature/claim-extraction
```

Open a pull request against the agreed integration branch. Do not merge unreviewed work directly into the stable branch.

## 5. Team communication
- **Daily stand-up:** What was completed, what is next, and what is blocked?
- **Task tracking:** Keep task ID, owner, status, and blocker current.
- **Sprint review:** Demonstrate completed functionality, not just describe it.
- **Retrospective:** Agree on practical improvements to collaboration and delivery.

## 6. Learning objective mapping
- **Agile:** backlog, sprint goals, ceremonies, incremental delivery.
- **Git collaboration:** branches, commits, pull requests, reviews, integration.
- **Architecture design:** component boundaries, interfaces, dependencies and data flow.
- **Team roles:** clear ownership with planned cross-functional collaboration.
