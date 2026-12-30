# Career Impact Tracker

**A practical GitHub automation for remembering what you accomplished at work.**

Created for professionals who want to set meaningful goals, capture contributions throughout the year and prepare for performance reviews with evidence rather than memory. Suitable for any profession, not just engineering or cybersecurity.

## What it does

| When (UTC) | What happens |
| --- | --- |
| First day of January, 09:15 | Annual professional goals issue |
| Every Friday, 09:15 | A short reflection prompt in your current month's issue |
| First day of each month, 09:15 | New monthly log and a reflection prompt in the previous open log |
| First day of January, April, July, October | Review issue for the previous quarter |
| First day of December | Year-end performance review preparation issue |

The tracker runs every year. Scheduled GitHub Actions can be delayed; these times are intended schedules, not guaranteed delivery times. In the UK, 09:15 UTC is 09:15 GMT or 10:15 BST.

## Get started in five minutes

1. Create a **private** GitHub repository, e.g. `my-career-impact-tracker`. If copying a public template, choose Private when creating your copy. Do not fork a public repo for sensitive records.
2. Upload the contents of this folder (not the enclosing folder) to the default branch, preserving `.github/workflows/career-check-in.yml`. You can also clone your new repository locally and copy the contents into it before committing and pushing. Confirm the hidden `.github` directory is included.
3. In repository **Settings → General → Features**, make sure Issues is enabled. Make sure GitHub Actions is allowed in Settings → Actions; the workflow requests only read access to contents and write access to issues. Organisation policy may restrict it.
4. For prompts to mention and assign you, create a repository variable in **Settings → Secrets and variables → Actions → Variables** named `CAREER_TRACKER_ASSIGNEE`, with your GitHub username (without `@`). This is optional. Check your notification preferences and subscribe to the monthly issues; notifications depend on your settings.
5. Open the repository's **Actions → Career check-in → Run workflow**, select `setup` and run it. To prepare for January 2027 in advance, enter `2027-01-01` in the optional date field. You should see a goals issue and January impact log under Issues. On later runs leave the date blank. If the workflow button is absent, check Actions is enabled and the workflow is on the default branch.

No external AI service, personal access token, paid dependency or spreadsheet is needed. GitHub Actions usage is subject to your GitHub plan and quota.

## How to use it

- **January:** edit your annual goals issue with 3–5 goals, measures, dates and support needed. Use goal IDs (G1–G5).
- **Friday:** open the monthly log and reply to the new prompt. Spend 5–10 minutes recording outcomes, not a list of every task.
- **Monthly:** reflect on the strongest outcomes, obstacles, feedback and next steps. Close the previous log when done. Keep the current log open to receive prompts.
- **Quarterly:** review the last three months, update goals and take the review to a manager conversation. The January quarterly prompt covers the previous year's Q4; close it if it does not apply.
- **December:** consolidate your strongest evidence into your self-reflection, promotion discussion or CV. Update the year-end issue until the year is actually over.

### Example: turn work into an achievement statement

**Activity:** Helped the team prepare for a certification assessment.

**Impact statement (fictional):** Coordinated evidence owners and introduced a readiness checklist, reducing incomplete evidence submissions during the pilot from 12 to 3. Helped the team identify gaps before formal assessment. Evidence reference: approved internal tracker. Goal G1.

Other contributions worth recording: improving a process, preventing a risk, resolving a blocker, mentoring a colleague, influencing a decision, delivering a project, learning and applying a new skill, or receiving constructive feedback. Use real, verified measures; qualitative outcomes count too.

## Privacy and professional responsibility

Private GitHub does not automatically mean your employer authorises it for company information. Record only information you are authorised to store in this repository. Never include work documents, confidential project names, employee or customer data, security findings, credentials, internal URLs or unpublished figures. Keep actual evidence in approved workplace systems. For restricted work, use an approved organisational environment instead, or keep only permitted non-confidential career reflections in your personal repository.

The automation refuses to write to a public repository, and scheduled jobs are disabled there. Keep your own repository private: making it public later could expose its existing issues and comments. A public template should contain only this code and fictional examples, never your personal logs.

## Design and maintenance

The workflow uses GitHub's built-in token and runs a standard-library Python script. It creates one monthly issue rather than one issue per week. Duplicate runs reuse existing issue titles and weekly/month-end comment markers; leave the generated issue titles unchanged. Closed issues are not reopened. The `setup` action creates goals and a monthly log, while the other manual actions let you rerun a missed check-in. `quarterly` always reviews the quarter before the supplied date. `annual-review` uses the date's calendar year.

To change the scheduled time, edit the two cron expressions in `.github/workflows/career-check-in.yml` **and** their matching strings in `tracker.py` and tests. To stop reminders, disable the workflow from Actions. To customise the prompts, edit the files in `templates/`.

To run the offline tests locally from the project root:

```bash
python3 -m unittest discover -s tests -v
```

The tests use an in-memory GitHub substitute and never access your actual issues. A live setup run in a private repository is still required to confirm permissions and notifications.

## Share this resource

Keep the distribution repository separate from your personal private repository. If publishing the code as an open-source project, select a licence appropriate for the project before making it public, and turn on the Template repository setting. Invite others to create their own private copy.

GitHub documentation: [workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax) and [issue comments API](https://docs.github.com/en/rest/issues/comments).
