# Enquiry Tracker: Case Study

A Flask web app that helps a small business owner track customer enquiries, follow-ups and customer commitments. It is a learning and portfolio project built over 77 days. All demo data is fictional.

## The problem

Small businesses often handle enquiries across phone, email and messaging apps. Follow-ups get forgotten, and promises made to customers are not tracked. The result is lost sales and unhappy customers.

## The solution

Enquiry Tracker keeps each enquiry in one place with an owner, priority, next action and follow-up date. It also records what was promised to the customer, who is responsible and by when, then shows what is due or overdue.

## Screenshots

### Dashboard and weekly review
![Dashboard top](screenshots/01-dashboard-top.png)

### Enquiries and commitments that need action
![Action needed](screenshots/02-action-needed.png)

### Enquiry details with a customer commitment
![Enquiry details](screenshots/03-enquiry-details.png)

### All enquiries with filters
![All enquiries](screenshots/04-all-enquiries.png)

## Key features

- User registration and login, with an admin role
- Create, view, update and delete enquiries
- Search and filter by status, priority, assignee and source
- Follow-up dates, overdue detection and follow-ups due today
- Customer commitments with a due date, responsible person and an Open, Completed or Missed status
- Weekly review: open enquiries, open pipeline value, high-priority open enquiries, and commitments completed or missed this week
- CSV export
- AI-assisted follow-up suggestions, reviewed by a person before use

## Technology

Python, Flask, SQLite, HTML, CSS, Jinja templates and Pytest.

## Testing

13 automated tests pass. I also tested the main workflows manually in the browser: creating enquiries, adding and completing commitments, closing and deleting enquiries, and checking the dashboard figures.

## How the feedback shaped it

People who reviewed the project on LinkedIn pointed out that tracking a follow-up is not the same as keeping a promise, and that a clear owner and next action matter most. That led to the customer commitments feature.

## Limitations

- A learning and portfolio project, not a production CRM
- Not deployed publicly
- `app.py` is a single long file of about 2,200 lines and should be split into modules
- Weekly figures count commitments by when their status was last updated
- Uses SQLite, which suits a single user or small team
- No automated reminders yet
- AI suggestions need human review and are not guaranteed to be correct

## Run locally

```powershell
py -m pip install -r requirements.txt
py app.py
```

Then open `http://127.0.0.1:5001` and register a user.

## What I would do next

- Split `app.py` into modules
- Add automated reminders for overdue items
- Standardise enquiry fields across channels
- Deploy a public demo with fictional data