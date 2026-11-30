# Hijoozati — Approved Feature Additions

Branch: feature/glassmorphism-booking-suite

## Approved for implementation (12 items)

Only these numbered proposals are approved. Do not implement the other proposal ideas unless the user explicitly approves them.

1. Show the weekday and date clearly.
2. Show today's booking count.
3. Show the number of available hours today.
4. Show a daily occupancy percentage indicator.
5. Highlight the current time slot.
6. Allow quick navigation to a selected date.
7. Open booking details when a booking slot/card is tapped.
13. Show upcoming bookings on the home screen.
14. Warn when the user attempts to book an already-booked slot.
15. Ask for confirmation before deleting a booking.
21. Add private notes to each booking.
25. Show an elegant welcome/splash screen when opening the app.

## Data preservation and recurring booking rules

- Preserve every existing regular booking and fixed/recurring subscription.
- Do not clear, reset, drop, or recreate the SQLite database.
- Do not delete or rewrite existing booking records during migration.
- A newly created weekly fixed subscription may have a future start date.
- Before that start date, its recurring weekday/time remains available.
- Starting from the chosen start date/week, show the same weekday and start time as fixed/booked every week indefinitely.
- Prevent regular bookings from conflicting with active fixed bookings, including future occurrences.
- Existing fixed subscriptions must remain valid and must not disappear or be shifted by a schema migration.
- A regular booking lasts one hour; fixed bookings display the start time only.
- The existing weekly calendar and unlimited recurrence horizon remain the chosen behavior.

## Existing approved layout adjustments

- Remove the app logo/image from the dashboard header.
- Move the upper dashboard content slightly down.
- Lift the lower navigation area/icons slightly, leaving a small safe margin below.
- Keep default, responsive screen sizing; do not add user controls for resizing or repositioning UI elements.

## Explicitly not approved

- The 25 additional interface/smoothness/effects ideas proposed after this list are suggestions only, not approved for implementation yet.
- Do not add automatic backups.
- Do not add external services, cloud dependencies, or accounts for these features. Implement locally within the Android app.
- Do not implement any unapproved suggestion or unrelated feature.
- Do not rebuild the app from scratch; preserve existing app functionality.

## Verification requirements

- Build the Android APK after implementation.
- Do not claim an APK is ready until the workflow succeeds and the APK artifact is verified.
- Do not claim runtime/device testing unless it was actually performed.
