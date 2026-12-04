# Day 75 Notes — Customer Commitments

## What I built today

I added customer commitment tracking to the Enquiry Tracker.

A customer commitment records what was promised to a customer, when it is due, and who is responsible for completing it.

## Why I added it

After publishing my Days 41–70 LinkedIn post, I received useful feedback.

One commenter pointed out that a completed follow-up does not always mean that the customer’s expectation has been met.

For example, a business may mark a follow-up as complete after sending a message. However, if the business promised to send a quotation by 3 pm and did not send it, the customer sees a broken promise.

This feedback helped me understand an important distinction:

- A follow-up is a task to contact a customer.
- A commitment is a promise made to a customer.

## Features added

I added the following:

- Customer commitment records
- Commitment description
- Due date
- Optional due time
- Responsible person
- Commitment status
- Mark commitment as completed
- Mark commitment as missed
- Dashboard section for commitments due today
- Dashboard section for overdue commitments
- Dashboard section for follow-ups due today

## How it works

When a user creates an enquiry, they can set a follow-up date.

They can also open the enquiry and add a customer commitment.

For example:

- Commitment: Send quotation by 3 pm
- Due date: Today
- Responsible person: Safwan Umair
- Status: Open

The dashboard shows:

- Follow-ups due today
- Customer commitments due today
- Overdue customer commitments

When the quotation is sent, the user can mark the commitment as completed.

If the due date passes and the commitment is still open, it appears under overdue commitments.

## Testing

I ran all 10 automated tests and they passed.

I also tested the application in the browser.

I created an enquiry with a follow-up date of today and confirmed that it appeared under “Follow-ups due today.”

I also added a customer commitment due today and confirmed that it appeared under “Customer commitments due today.”

## Problems I solved

At first, I added the new follow-up function inside the wrong part of app.py.

This caused a syntax error because the function was placed inside a try block.

I fixed it by moving the function to the correct top-level position in the file.

I also updated the dashboard template so that it displays the user’s role after login.

## What I learned

Customer commitment tracking makes the Enquiry Tracker more practical.

It is not enough to track when a business will contact a customer.

A small business also needs to track what it promised to deliver, when it promised to deliver it, and who is responsible for completing it.

This improvement makes the tracker more useful for reliability, accountability, and customer follow-through.

## Next step

For Day 76, I will improve the dashboard and weekly review view so a small business owner can quickly see:

- What is due today
- What is overdue
- What was completed this week
- What was missed
- Which enquiries need attention