# Day 76 Notes — Weekly Review and Open Pipeline

## What I built today

I added a weekly review and open pipeline summary to the Enquiry Tracker dashboard.

## Why I added it

Day 75 added customer commitments and a follow-ups due today section. The owner could see what was due today, but there was no simple way to review the week.

The weekly review answers questions such as how many enquiries are still open, how much business value is in the open pipeline, and how many commitments were completed or missed this week.

## Features added

- Open enquiries count
- Open pipeline value
- High-priority open enquiries count
- Commitments completed this week
- Commitments missed this week

Weeks start on Monday.

## How it works

A new function, get_weekly_review_summary, takes the user's enquiries and all of their commitments.

Enquiries with a Closed status are excluded from the open pipeline.

A commitment is counted as completed or missed this week if its status is Completed or Missed and it was last updated on or after Monday of the current week.

## Testing

I added a new test file with three tests, and all 13 automated tests passed.

I also tested the dashboard in the browser. I created enquiries with different values and priorities, marked commitments as completed and missed, closed an enquiry, and deleted an enquiry. The dashboard figures changed as expected.

## Problems I solved

While preparing Day 76, I accidentally pasted the Day 76 dashboard template into the Day 75 folder. This caused errors because the Day 75 application did not provide the data the new template needed.

I fixed it by restoring the correct Day 75 template and rebuilding Day 76 in a fresh folder, step by step, with a checkpoint after each change.

## What I learned

Working in small steps with a test run after each one made it easier to find mistakes.

Keeping each day's folder separate also matters. A file from the wrong day can break a working project.

## Next step

For Day 77, I will prepare the portfolio case study and the demo, using fictional data, and then share the improved tracker with a small number of trusted contacts for feedback.