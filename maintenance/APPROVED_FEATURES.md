# Hijoozati — Approved Implementation Scope

Branch: feature/glassmorphism-booking-suite

## Approved booking and management features
- Show weekday and date clearly.
- Show today's booking count and available hours.
- Show daily occupancy percentage.
- Highlight the current hour.
- Navigate directly to a chosen date.
- Open booking details from a slot/card.
- Show upcoming bookings on the dashboard.
- Warn clearly about booking conflicts.
- Confirm before deleting any booking.
- Add private notes to regular and fixed bookings.
- Show an elegant first-launch welcome screen.

## Approved interface and motion features (all 25)
1. Dark navy/black gradient background.
2. Glassmorphism cards.
3. Subtle illuminated borders.
4. Consistent card and button corner radii.
5. Better spacing and reduced crowding.
6. Consistent typography hierarchy.
7. Clear secondary text.
8. Gradient buttons.
9. Tactile press animation.
10. Ripple touch feedback.
11. Smooth page transitions.
12. Fade-in page content.
13. Staggered card entrance.
14. Smooth week/calendar changes.
15. Clear selected-slot highlight.
16. Smooth visual distinction between available/booked/fixed states.
17. Success feedback after booking.
18. Gentle feedback for conflicts.
19. Consistent elegant booking-detail dialogs.
20. Fixed bottom navigation with active-state indicator.
21. Consistent icon sizes and style.
22. Lightweight progress/loading feedback where applicable.
23. Smooth scrolling and performance-conscious motion.
24. Avoid heavy effects on modest devices.
25. Respect system bars, safe insets and responsive dimensions.

## Data integrity and recurrence rules
- Preserve every existing regular booking and fixed/recurring subscription.
- Never clear, reset, drop, or recreate the SQLite database.
- Add database changes only with non-destructive migrations.
- New weekly fixed subscriptions may start on a future date.
- Before the chosen start date, their weekly weekday/time remains available.
- From the start date onward, the same weekday and start time are booked every week indefinitely.
- Prevent conflicts between regular bookings and active fixed subscriptions, including future start dates.
- Existing fixed subscriptions remain valid; their start dates and records are not shifted.
- Regular bookings last one hour; fixed subscriptions display start time only.
- Weekly calendar and unlimited recurrence horizon remain in effect.

## Layout constants
- No app logo/image in the dashboard header.
- Upper dashboard content sits slightly lower.
- Bottom navigation/icons sit slightly higher, with a safe lower margin.
- Keep responsive default screen sizing; no user-facing resize/reposition controls.

## Explicit exclusions
- No automatic backups.
- No cloud, external APIs, external services, or accounts for these features.
- No unrelated features beyond this approved scope.
- Preserve the existing application; do not rebuild from scratch.

## Verification
- Build and verify the APK artifact before claiming completion.
- Do not claim device/runtime testing unless actually performed.
