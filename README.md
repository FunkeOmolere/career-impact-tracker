# Career Impact Tracker

### Set goals. Document impact. Own your growth.

An open-source career development automation created by **Funke Omolere** to help professionals document their achievements, track their growth and prepare for meaningful career conversations throughout the year.

`GitHub Actions` | `Python` | `MIT License`

---

## Why I built this

Every year, when performance review season comes around, many of us find ourselves trying to remember what we accomplished months ago.

We search through emails, meeting notes, project trackers and old conversations, trying to piece together a year's worth of contributions.

And often, some of our most meaningful work goes undocumented.

Preparing for my own year-end reflection reminded me of how valuable it would be to have a consistent system for capturing professional impact throughout the year.

So I created Career Impact Tracker.

The idea is simple: spend a few minutes reflecting regularly, rather than trying to reconstruct an entire year in December.

This tool is designed for professionals across all industries and career stages, not just those working in technology.

## What it does

Career Impact Tracker uses GitHub Actions to automatically create structured career development check-ins throughout the year.

| Frequency | What you receive |
|---|---|
| January | Annual goal-setting and professional development template |
| Every Friday | Weekly achievement and impact reflection |
| Monthly | Monthly impact log and reflection |
| Quarterly | Career progress and goal review |
| December | Year-end performance review preparation |

### Annual goal setting

Define what you want to achieve, why it matters, how you will measure success and what support you need.

### Weekly reflection

Spend 5–10 minutes documenting:

- Contributions and achievements
- Business or team impact
- Evidence references
- Feedback and recognition
- Challenges and lessons learned
- Progress towards your goals
- Priorities for the following week

### Monthly reflection

Review your most meaningful contributions, identify areas for improvement and plan your next steps.

### Quarterly career review

Assess your progress against annual goals and prepare for conversations with your manager, mentor or career sponsor.

### Year-end review

Use your documented contributions to prepare your self-assessment, performance review, promotion discussions or CV updates.

The automation provides the structure and reminders. You remain responsible for recording and reviewing your achievements.

---

## See it in action

From setting your annual goals to preparing for your performance review, Career Impact Tracker supports reflection throughout the year.

### 1. Set your annual goals

Define meaningful objectives, success measures, target dates and the support you need to achieve them.

![Annual professional goals](./annual-goals.webp)

### 2. Track your monthly impact

Capture priorities, achievements, feedback, development opportunities and contributions that might otherwise go unnoticed.

![Monthly career impact tracker](./monthly-impact.webp)

### 3. Reflect every Friday

Receive automated check-ins that encourage you to document your contributions, outcomes, lessons and evidence in just 5–10 minutes.

![Automated weekly career check-in](./weekly-check-in.webp)

### 4. Prepare for your performance review

Bring together your documented achievements, measurable impact, personal reflections and priorities for future growth.

![Year-end performance review preparation](./year-end-review.webp)

*Screenshots are from a demonstration repository using sample check-ins.*

---

## Getting started

You do not need to know Python or write any code to use the tracker.

### 1. Create your own private tracker

You will need a GitHub account.

At the top of this repository:

1. Click **Use this template**.
2. Select **Create a new repository**.
3. Give your repository a name, such as `my-career-tracker`.
4. Set its visibility to **Private**.
5. Click **Create repository from template**.

**Do not record your personal career information in this public template.**

### 2. Enable Issues and Actions

In your newly created private repository:

- Go to **Settings → General → Features** and ensure Issues is enabled.
- Open the **Actions** tab and enable workflows if prompted.
- Ensure GitHub Actions is permitted by your repository settings.

### 3. Configure personal reminders

This step is optional but recommended.

Navigate to:

**Settings → Secrets and variables → Actions → Variables**

Click **New repository variable** and enter:

| Field | Value |
|---|---|
| Name | `CAREER_TRACKER_ASSIGNEE` |
| Value | Your GitHub username, without the @ symbol |

Save the variable.

The automation will assign generated issues to you and mention you in reflection reminders.

Notifications depend on your GitHub notification preferences.

### 4. Run your first check-in

Navigate to:

**Actions → Career check-in → Run workflow**

Select:

| Field | Value |
|---|---|
| Branch | `main` |
| Action | `setup` |
| Optional date | Leave blank to start today |

If preparing for a future year, you can enter its starting date using the YYYY-MM-DD format.

Click **Run workflow**.

Once the workflow completes successfully, open the **Issues** tab.

Your annual career goals and current monthly impact log should now be available.

### 5. Make it a habit

Set aside 5–10 minutes every Friday to reflect on your week.

Respond to the automated check-in in your monthly issue. You can also record achievements whenever they happen.

You do not need to manually run the workflow every week. Scheduled automation handles the reminders.

---

## Documenting impact, not just activity

A valuable career reflection explains the difference your work made.

Here is a fictional example:

**Activity:**

Reviewed and improved a team's evidence collection process.

**Impact:**

Introduced a structured evidence checklist that reduced incomplete submissions during a pilot from 12 to 3, helping the team identify gaps ahead of an assessment.

| Reflection | Example |
|---|---|
| Goal | Improve operational efficiency |
| Contribution | Introduced a structured evidence checklist |
| Impact | Reduced incomplete submissions during the pilot |
| Evidence | Approved internal project records |
| Learning | Clear ownership and expectations reduce rework |
| Next step | Review opportunities to improve the wider process |

Use genuine, verified outcomes. Not every contribution needs to have a numerical result.

### Other achievements worth documenting

- Delivering a successful project
- Improving a process
- Reducing risk
- Solving a difficult problem
- Influencing a business decision
- Supporting or mentoring colleagues
- Demonstrating leadership
- Receiving positive or constructive feedback
- Learning and applying a new skill
- Overcoming a professional challenge
- Taking on additional responsibilities

Remember to capture the work that might otherwise go unnoticed.

---

## Automation schedule

| Trigger | Scheduled time (UTC) |
|---|---|
| Weekly reflection | Friday, 09:15 |
| Monthly check-in | First day of each month, 09:15 |
| Quarterly review | 1 January, April, July and October |
| Annual goal setting | 1 January |
| Year-end review | 1 December |

The tracker is reusable each year.

Scheduled GitHub Actions may be delayed. Notification delivery also depends on your GitHub settings.

## Manual check-ins

You can manually trigger any of the following actions:

| Action | Purpose |
|---|---|
| `setup` | Initialise annual goals and monthly log |
| `weekly` | Generate a weekly reflection |
| `monthly` | Start a monthly log and prompt reflection on the previous open month |
| `quarterly` | Review the previous quarter |
| `annual-goals` | Generate annual goal-setting template |
| `annual-review` | Generate year-end review template |

Leave the optional date blank for today's UTC date or provide a date to generate a specific period.

Repeated runs are designed to avoid creating duplicate issues or duplicate reflection reminders. Keep the generated issue titles unchanged.

Keep your current monthly issue open to receive weekly prompts.

---

## Privacy and responsible use

Your professional information deserves appropriate protection.

Career Impact Tracker is designed to operate in **private GitHub repositories**. The automation includes a safeguard to prevent writing career records to public repositories.

However, a private repository is not automatically an employer-approved storage location.

Never include:

- Confidential company documents
- Customer or employee information
- Internal security findings
- Passwords, API keys or credentials
- Confidential business metrics
- Internal project links
- Private feedback about colleagues

Keep supporting evidence within your organisation's approved systems and record only information you are authorised to store externally.

Never change your personal tracker to public visibility.

---

## Technical overview

- GitHub Actions for scheduled automation
- Python standard library for workflow logic
- GitHub Issues for structured career reflections
- Markdown templates for goals and check-ins
- GitHub's built-in authentication token
- Duplicate prevention for repeated check-ins
- Private repository safeguards
- Automated offline functionality tests

No external AI service, personal access token or paid software dependency is required.

GitHub Actions usage remains subject to your account's plan and usage limits.

### Customisation

You can customise the reflection questions by editing the files in the `templates/` directory.

To change the automation schedule, update the cron expressions in `.github/workflows/career-check-in.yml` and the corresponding schedule logic in `tracker.py` and its tests.

You can also disable the workflow at any time from the Actions tab.

### Testing

Run the offline tests with:

    python3 -m unittest discover -s tests -v

These tests do not access your actual GitHub issues.

Manual workflows for goal setting, weekly reflection, monthly rollover, quarterly review and year-end review have been successfully tested in a private repository. Scheduled execution requires separate confirmation.

---

## About the creator

**Funke Omolere**

Cybersecurity, Governance, Risk and Compliance, and AI Governance professional, mentor and community builder.

I am passionate about making complex ideas practical, supporting professional development and creating resources that help people take ownership of their career journeys.

Connect with me on [LinkedIn](https://www.linkedin.com/in/funkeomolere/).

## Contributing

Suggestions, feedback and improvements are welcome.

If you find this resource useful, consider starring the repository and sharing it with someone who could benefit from it.

Please do not include personal or confidential career information in public issues or contributions.

## License

This project is released under the MIT License.

---

**Your career is more than your job title. Take time to recognise, document and communicate the impact you make.**

Created by Funke Omolere.
