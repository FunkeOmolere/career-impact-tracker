
"""Private career check-ins using GitHub Issues; standard library only."""

import datetime as dt
import json
import os
import re
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent


def template(name, period):
    return (
        ROOT / 'templates' / f'{name}.md'
    ).read_text(encoding='utf-8').replace('{{period}}', period)


class GitHub:
    def __init__(self, repo, token):
        if not re.fullmatch(r'[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+', repo):
            raise ValueError('Invalid repository name')

        self.base = 'https://api.github.com/repos/' + repo
        self.token = token

    def request(self, path='', method='GET', payload=None):
        data = json.dumps(payload).encode() if payload is not None else None

        request = Request(
            self.base + path,
            data=data,
            method=method,
            headers={
                'Authorization': f'Bearer {self.token}',
                'Accept': 'application/vnd.github+json',
                'X-GitHub-Api-Version': '2022-11-28',
                'User-Agent': 'career-impact-tracker',
                'Content-Type': 'application/json'
            }
        )

        try:
            with urlopen(request, timeout=30) as response:
                return json.load(response)
        except HTTPError as error:
            raise RuntimeError(
                f'GitHub request failed (HTTP {error.code}). '
                'Check Issues and workflow permissions.'
            ) from None

    def pages(self, path):
        page = 1

        while True:
            sep = '&' if '?' in path else '?'
            items = self.request(f'{path}{sep}per_page=100&page={page}')

            yield from items

            if len(items) < 100:
                break

            page += 1


def prior_month(day):
    return day.replace(day=1) - dt.timedelta(days=1)


def month_title(day):
    return f'Career impact log | {day:%Y-%m}'


def previous_quarter(day):
    start = day.replace(
        month=((day.month - 1) // 3) * 3 + 1,
        day=1
    )

    end = start - dt.timedelta(days=1)

    return f'{end.year} Q{(end.month - 1) // 3 + 1}'


class Tracker:
    def __init__(self, github, assignee=''):
        self.github = github

        if assignee and not re.fullmatch(
            r'[A-Za-z0-9](?:[A-Za-z0-9-]{0,38})',
            assignee
        ):
            raise ValueError(
                'CAREER_TRACKER_ASSIGNEE must be a GitHub username'
            )

        self.assignee = assignee
        repo = github.request()

        if not repo.get('private'):
            raise RuntimeError(
                'Career records must stay in a private repository.'
            )

        if not repo.get('has_issues'):
            raise RuntimeError(
                'Enable Issues in repository Settings first.'
            )

        self.issues = [
            i for i in github.pages('/issues?state=all')
            if 'pull_request' not in i
        ]

    def find(self, title):
        return next(
            (i for i in self.issues if i['title'] == title),
            None
        )

    def issue(self, title, body):
        existing = self.find(title)

        if existing:
            print(f'Already exists: #{existing["number"]} {title}')
            return existing

        payload = {
            'title': title,
            'body': body
        }

        if self.assignee:
            payload['assignees'] = [self.assignee]

        issue = self.github.request('/issues', 'POST', payload)

        self.issues.append(issue)

        print(f'Created #{issue["number"]}: {title}')

        return issue

    def comment_once(self, issue, marker, body):
        if not issue or issue['state'] != 'open':
            return

        path = f'/issues/{issue["number"]}/comments'

        tag = f'<!-- career-tracker:{marker} -->'

        if any(
            tag in (c.get('body') or '')
            for c in self.github.pages(path)
        ):
            return

        mention = f'@{self.assignee}\n\n' if self.assignee else ''

        self.github.request(
            path,
            'POST',
            {'body': f'{tag}\n{mention}{body}'}
        )

    def goals(self, day):
        self.issue(
            f'Annual career goals | {day.year}',
            template('goals', str(day.year))
        )

    def month(self, day):
        return self.issue(
            month_title(day),
            template('month', day.strftime('%B %Y'))
        )

    def monthly(self, day):
        self.month(day)

        previous = prior_month(day)

        self.comment_once(
            self.find(month_title(previous)),
            f'month-end-{previous:%Y-%m}',
            template('month-end', previous.strftime('%B %Y'))
        )

    def weekly(self, day):
        issue = self.month(day)

        year, week, _ = day.isocalendar()

        self.comment_once(
            issue,
            f'weekly-{year}-W{week:02}',
            template('week', day.isoformat())
        )

    def quarterly(self, day):
        period = previous_quarter(day)

        self.issue(
            f'Quarterly career review | {period}',
            template('quarter', period)
        )

    def annual_review(self, day):
        self.issue(
            f'Year-end career review | {day.year}',
            template('year-end', str(day.year))
        )

    def run(self, action, day, cron=''):
        if action == 'setup':
            self.goals(day)
            self.month(day)

        elif action == 'scheduled':

            # Use the triggering schedule rather than a strict
            # day check, to allow for delayed workflow runs.

            if cron == '15 9 * * 5':
                self.weekly(day)

            elif cron == '15 9 1 * *':
                self.monthly(day)

                if day.month == 1:
                    self.goals(day)

                if day.month in (1, 4, 7, 10):
                    self.quarterly(day)

                if day.month == 12:
                    self.annual_review(day)

            else:
                raise ValueError(
                    'Unknown schedule; update tracker.py '
                    'when changing cron expressions.'
                )

        else:
            actions = {
                'weekly': self.weekly,
                'monthly': self.monthly,
                'quarterly': self.quarterly,
                'annual-goals': self.goals,
                'annual-review': self.annual_review
            }

            if action not in actions:
                raise ValueError('Unknown action')

            actions[action](day)


def main():
    raw_date = os.environ.get('TRACKER_DATE', '')

    day = (
        dt.date.fromisoformat(raw_date)
        if raw_date
        else dt.datetime.now(dt.timezone.utc).date()
    )

    tracker = Tracker(
        GitHub(
            os.environ['GITHUB_REPOSITORY'],
            os.environ['GH_TOKEN']
        ),
        os.environ.get('TRACKER_ASSIGNEE', '')
    )

    tracker.run(
        os.environ.get('TRACKER_ACTION', 'setup'),
        day,
        os.environ.get('TRACKER_CRON', '')
    )


if __name__ == '__main__':
    main()
