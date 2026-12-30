import datetime as dt
import unittest

from tracker import Tracker, previous_quarter


class FakeGitHub:
    def __init__(self, private=True, has_issues=True):
        self.private = private
        self.has_issues = has_issues
        self.issues = []
        self.comments = {}

    def request(self, path='', method='GET', payload=None):
        if path == '' and method == 'GET':
            return {'private': self.private, 'has_issues': self.has_issues}
        if path == '/issues' and method == 'POST':
            issue = {'number': len(self.issues) + 1, 'state': 'open', **payload}
            self.issues.append(issue)
            return issue
        if path.endswith('/comments') and method == 'POST':
            self.comments.setdefault(path, []).append(payload)
            return payload
        raise AssertionError((path, method))

    def pages(self, path):
        return iter(self.issues if path.startswith('/issues?') else self.comments.get(path, []))


class TrackerTests(unittest.TestCase):
    def setUp(self):
        self.api = FakeGitHub()

    def run_action(self, action, date, cron=''):
        Tracker(self.api, 'test-user').run(action, dt.date.fromisoformat(date), cron)

    def test_setup_is_idempotent(self):
        self.run_action('setup', '2027-01-01')
        self.run_action('setup', '2027-01-01')
        self.assertEqual(len(self.api.issues), 2)
        self.assertEqual(self.api.issues[0]['title'], 'Annual career goals | 2027')
        self.assertEqual(self.api.issues[0]['assignees'], ['test-user'])

    def test_weekly_comments_do_not_duplicate(self):
        self.run_action('weekly', '2027-01-08')
        self.run_action('weekly', '2027-01-08')
        self.run_action('weekly', '2027-01-15')
        self.assertEqual(len(self.api.issues), 1)
        comments = self.api.comments['/issues/1/comments']
        self.assertEqual(len(comments), 2)
        self.assertIn('weekly-2027-W01', comments[0]['body'])

    def test_month_reflection_and_closed_issue(self):
        self.run_action('weekly', '2027-01-29')
        self.run_action('monthly', '2027-02-01')
        self.run_action('monthly', '2027-02-01')
        self.assertEqual(len(self.api.issues), 2)
        self.assertEqual(len(self.api.comments['/issues/1/comments']), 2)
        self.api.issues[1]['state'] = 'closed'
        self.run_action('weekly', '2027-02-05')
        self.assertNotIn('/issues/2/comments', self.api.comments)

    def test_review_dates_and_schedule(self):
        self.assertEqual(previous_quarter(dt.date(2027, 1, 1)), '2026 Q4')
        self.run_action('scheduled', '2027-04-01', '15 9 1 * *')
        self.run_action('scheduled', '2027-12-01', '15 9 1 * *')
        titles = {i['title'] for i in self.api.issues}
        self.assertIn('Quarterly career review | 2027 Q1', titles)
        self.assertIn('Year-end career review | 2027', titles)

    def test_scheduled_friday_and_first_day(self):
        self.run_action('scheduled', '2027-01-01', '15 9 1 * *')
        self.run_action('scheduled', '2027-01-01', '15 9 * * 5')
        titles = {i['title'] for i in self.api.issues}
        self.assertIn('Annual career goals | 2027', titles)
        self.assertIn('Career impact log | 2027-01', titles)
        self.assertEqual(sum(i['title'] == 'Career impact log | 2027-01' for i in self.api.issues), 1)

    def test_privacy_and_issues_gate(self):
        for api in (FakeGitHub(private=False), FakeGitHub(has_issues=False)):
            with self.assertRaises(RuntimeError):
                Tracker(api)
            self.assertEqual(api.issues, [])


if __name__ == '__main__':
    unittest.main()
