
# Career Impact Tracker

### Set goals. Document impact. Own your growth.

A free, open-source career development resource created by **Funke Omolere** to help professionals document their achievements, track their growth and prepare for meaningful career conversations throughout the year.

Available in two editions: **GitHub Automation** and **Microsoft Excel**.

`GitHub Actions` | `Python` | `Microsoft Excel` | `MIT License`

---

## Choose your edition

Whether you prefer automated reminders or a familiar spreadsheet, Career Impact Tracker gives you a structured way to take ownership of your professional development.

| Feature | GitHub edition | Excel edition |
|---|---|---|
| Annual goal setting | Automated template | Editable worksheet |
| Weekly achievements | Automatic reminders | Achievement log |
| Monthly reflection | Automated template | Monthly review worksheet |
| Quarterly review | Automated template | Quarterly review worksheet |
| Year-end performance review | Structured review | Structured review |
| Technical skills required | No coding, but GitHub setup | None |
| GitHub account required | Yes | No |
| Cost of the tracker | Free | Free |

### Download the Excel edition

**[Download Career Impact Tracker 2027 (.xlsx)](./Career-Impact-Tracker-2027.xlsx?raw=true)**

No GitHub account, coding or automation setup required. Open the workbook in Microsoft Excel, save your own private copy and start documenting your growth.

### Get the GitHub edition

**[Create your own private tracker](https://github.com/FunkeOmolere/career-impact-tracker/generate)**

Create a private copy of this repository and follow the GitHub setup instructions below.

---

## Why I built this

Every year, when performance review season comes around, many of us find ourselves trying to remember what we accomplished months ago.

We search through emails, meeting notes, project trackers and old conversations, trying to piece together a year's worth of contributions.

And often, some of our most meaningful work goes undocumented.

Preparing for my own year-end reflection reminded me of how valuable it would be to have a consistent system for capturing professional impact throughout the year.

So I created Career Impact Tracker.

The idea is simple: spend a few minutes reflecting regularly, rather than trying to reconstruct an entire year in December.

This resource is designed for professionals across all industries and career stages, not just those working in technology.

---

## What it helps you do

| Frequency | Activity |
|---|---|
| January | Set annual professional and development goals |
| Every Friday | Document achievements, impact and learning |
| Monthly | Reflect on contributions and plan next steps |
| Quarterly | Review career progress and adjust goals |
| December | Prepare for performance reviews and career conversations |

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

---

## Excel edition

The Excel edition is designed for professionals who prefer spreadsheets or do not use GitHub.

### What's included

| Worksheet | Purpose |
|---|---|
| Start Here | Instructions and automatic progress dashboard |
| Goals | Professional goals, success measures, deadlines and progress |
| Wins Log | Achievements, impact, feedback and learning |
| Monthly Review | Monthly contributions and priorities |
| Quarterly Review | Career progress, challenges and development |
| Year End Review | Performance review preparation and self-reflection |

The workbook includes:

- Automatic achievement counts
- Goal status dropdown menus
- Achievement categories
- 200 achievement entry rows
- Twelve monthly reflection periods
- Four quarterly reviews
- Year-end preparation checklist
- Guidance on responsible information handling

### Getting started with Excel

1. [Download the workbook](./Career-Impact-Tracker-2027.xlsx?raw=true).
2. Open it in Microsoft Excel.
3. Save your own copy in an approved private storage location.
4. Read the Start Here worksheet.
5. Define your professional goals.
6. Update your Wins Log throughout the year.
7. Complete your monthly, quarterly and annual reflections.

The Excel edition calculates achievement totals automatically but does not send automated reminders.

Consider setting a recurring Friday calendar reminder to build a consistent reflection habit.

The workbook is provided free of charge. Any Microsoft Excel licensing requirements are separate.

---

## GitHub edition

The GitHub edition uses GitHub Actions to automatically create structured career development check-ins throughout the year.

No programming knowledge is needed to configure or use the tracker.

### See it in action

#### 1. Set your annual goals

Define meaningful objectives, success measures, target dates and the support you need to achieve them.

![Annual professional goals](./annual-goals.webp)

#### 2. Track your monthly impact

Capture priorities, achievements, feedback, development opportunities and contributions that might otherwise go unnoticed.

![Monthly career impact tracker](./monthly-impact.webp)

#### 3. Reflect every Friday

Receive automated check-ins that encourage you to document your contributions, outcomes, lessons and evidence.

![Automated weekly career check-in](./weekly-check-in.webp)

#### 4. Prepare for your performance review

Bring together your documented achievements, measurable impact, personal reflections and priorities for future growth.

![Year-end performance review preparation](./year-end-review.webp)

*Screenshots show demonstration check-ins, not personal career records.*

---

## Getting started with GitHub

### 1. Create your own private tracker

You will need a GitHub account.

At the top of this repository:

1. Click **Use this template**.
2. Select **Create a new repository**.
3. Give your repository a name, such as `my-career-tracker`.
4. Set its visibility to **Private**.
5. Create your repository.

**Do not record your personal career information in this public template.**

### 2. Enable Issues and Actions

In your newly created private repository:

- Go to Settings → General → Features and ensure Issues is enabled.
- Open the Actions tab and enable workflows if prompted.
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

If preparing for a future year, enter its starting date using the YYYY-MM-DD format, for example `2027-01-01`.

Click **Run workflow**.

Once the workflow completes successfully, open the Issues tab.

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

## GitHub automation schedule

| Trigger | Scheduled time (UTC) |
|---|---|
| Weekly reflection | Friday, 09:15 |
| Monthly check-in | First day of each month, 09:15 |
| Quarterly review | 1 January, April, July and October |
| Annual goal setting | 1 January |
| Year-end review | 1 December |

The GitHub tracker is reusable each year.

Scheduled GitHub Actions may be delayed. Notification delivery also depends on your GitHub settings.

### Manual check-ins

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

The GitHub edition is designed to operate in **private repositories** and includes a safeguard to prevent writing career records to public repositories.

The Excel edition should be stored in a private, approved location.

However, neither a private GitHub repository nor a locally stored Excel workbook is automatically an employer-approved storage location.

Never include:

- Confidential company documents
- Customer or employee information
- Internal security findings
- Passwords, API keys or credentials
- Confidential business metrics
- Internal project links
- Private feedback about colleagues

Keep supporting evidence within your organisation's approved systems and record only information you are authorised to store.

Never change your personal GitHub tracker to public visibility or upload your completed Excel workbook to this public repository.

This resource supports personal career development. It does not replace your organisation's formal performance management process.

---

## Technical overview

### GitHub edition

- GitHub Actions for scheduled automation
- Python standard library for workflow logic
- GitHub Issues for structured reflections
- Markdown templates
- GitHub's built-in authentication token
- Duplicate prevention
- Private repository safeguards
- Automated offline functionality tests

No external AI service, personal access token or paid software dependency is required.

GitHub Actions usage remains subject to your account's plan and usage limits.

### Excel edition

- Standard Excel workbook format (.xlsx)
- Built-in formulas
- Dropdown menus and data validation
- Automatic achievement counts
- No macros or external service integrations

### Customisation

For GitHub, customise the reflection questions by editing the files in the `templates/` directory.

To change the automation schedule, update the cron expressions in `.github/workflows/career-check-in.yml` and the corresponding schedule logic in `tracker.py` and its tests.

You can disable the workflow at any time from the Actions tab.

For Excel, customise the worksheets to suit your professional goals. If extending the Wins Log beyond the provided rows, update the calculation ranges accordingly.

### Testing

Run the GitHub offline tests with:

    python3 -m unittest discover -s tests -v

These tests do not access your actual GitHub issues.

Manual workflows for goal setting, weekly reflection, monthly rollover, quarterly review and year-end review have been successfully tested in a private repository.

Scheduled execution requires separate confirmation.

The Excel workbook's achievement counting formulas have been tested with sample entries. Testing in the Microsoft Excel desktop application is pending.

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
