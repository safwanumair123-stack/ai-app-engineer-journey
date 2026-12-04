# Day 75 — Customer Commitments

## Project

Enquiry Tracker

## Day 75 objective

Add customer commitment tracking to the Enquiry Tracker.

A follow-up records when a business plans to contact a customer. A customer commitment records what the business promised to deliver, when it is due, and who is responsible for completing it.

This improvement was inspired by feedback received on the Days 41–70 LinkedIn post: a completed follow-up does not always mean that a customer’s expectation has been met.

## What was added

- Customer commitment records linked to enquiries
- Commitment description
- Commitment due date
- Optional commitment due time
- Responsible person
- Commitment status: Open, Completed, or Missed
- Dashboard section for commitments due today
- Dashboard section for overdue commitments
- Dashboard section for follow-ups due today
- Ability to mark a commitment as completed or missed
- Commitments are removed when their related enquiry is deleted

## Business value

The tracker now helps a small business owner see:

- Which enquiries need follow-up today
- Which customer promises are due today
- Which customer promises are overdue
- Who is responsible for each commitment
- Whether a commitment was completed or missed

This supports more reliable customer follow-through.

## Example

A customer asks for a quotation.

The business creates an enquiry and sets a follow-up date for today.

The business also adds a customer commitment:

- Commitment: Send quotation by 3 pm
- Due date: Today
- Responsible person: Safwan Umair
- Status: Open

The dashboard shows the commitment under “Customer commitments due today.”

After the quotation is sent, the user marks the commitment as completed.

## Technical implementation

- Python
- Flask
- SQLite
- HTML
- CSS
- Jinja templates
- Pytest

## Database changes

A new table was added:

```sql
customer_commitments
```

It stores:

- Enquiry ID
- User ID
- Commitment description
- Due date
- Due time
- Responsible person
- Status
- Created at
- Updated at

## Testing

All 10 existing automated tests pass.

Manual browser testing confirmed that:

- An enquiry with a follow-up date of today appears under “Follow-ups due today.”
- A commitment with a due date of today appears under “Customer commitments due today.”
- A completed commitment no longer appears in the due-today dashboard section.
- An overdue open commitment appears under “Overdue customer commitments.”
- A missed commitment no longer appears in the overdue dashboard section.
- Deleting an enquiry removes its related commitment.

## Learning

Tracking a follow-up is not the same as tracking a customer promise.

A follow-up can be marked as complete after contacting a customer, but the customer may still be waiting for a quotation, sample, reply, or delivery update.

By separating follow-ups from commitments, the Enquiry Tracker becomes more useful for small businesses that need to manage both communication and delivery reliability.