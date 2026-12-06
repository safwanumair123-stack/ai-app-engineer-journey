# Day 76 — Weekly Review and Open Pipeline

## Project

Enquiry Tracker

## Day 76 objective

Add a weekly review and open pipeline summary to the dashboard so a small business owner can see how the week is going at a glance.

Day 75 added customer commitments and follow-ups due today. Day 76 builds on that by summarising the week: what is still open, what was completed, and what was missed.

## What was added

- Weekly review and open pipeline section on the dashboard
- Open enquiries count
- Open pipeline value (total estimated value of enquiries that are not closed)
- High-priority open enquiries count
- Commitments completed this week
- Commitments missed this week
- Weeks start on Monday
- A new calculation function, `get_weekly_review_summary`
- A new database query that retrieves all commitments for a user, including completed and missed ones
- Three new automated tests in `tests/test_weekly_review.py`

## Business value

The dashboard now answers a weekly question for a small business owner:

- How many enquiries are still open?
- How much potential business value is in the open pipeline?
- How many high-priority enquiries are still open?
- How many customer promises were kept this week?
- How many customer promises were missed this week?

This supports a simple weekly review routine without needing a full CRM or reporting tool.

## Technical implementation

- Python
- Flask
- SQLite
- HTML
- CSS
- Jinja templates
- Pytest

## Testing

All 13 automated tests pass: the 10 existing tests and 3 new tests.

The new tests check that:

- Commitments completed or missed this week are counted, and older ones are ignored
- The open pipeline excludes closed enquiries
- Overdue follow-ups and overdue commitments are counted correctly

Manual browser testing confirmed that:

- Open enquiries and pipeline value update when enquiries are created
- High-priority open enquiries are counted correctly
- Completed and missed commitments appear in the weekly counts
- Closing an enquiry reduces the open pipeline
- Deleting an enquiry works without errors

## Limitations

- A commitment is counted in the weekly review based on when its status was last updated, not when it was originally due.
- The tracker is a learning and portfolio project, not a production CRM.
- Weekly figures use the server's local date.

## Learning

A list of tasks is not the same as a review. Counting what was completed, missed, and still open turns the tracker from a record-keeping tool into something that supports a regular business routine.