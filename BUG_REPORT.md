# BUG REPORT

## Issue 1: Incorrect surface area calculation

The function `calculate_feet` currently calculates the volume (Length * Width * Height), but it should calculate the wall surface area:  
((Length * 2) + (Width * 2)) * Height.

This causes an incorrect paint coverage estimate.

## Issue 2: Gallons calculation incorrect

The function `calculate_gallons_required` divides by 350 and uses floor division.  
The project states paint coverage is 400 sq ft per gallon, and gallons should be rounded UP, not down.

## Steps to reproduce

Run the unit tests in `tests/test_paint_api.py` to see failures on these.

## Suggested fixes

- Update `calculate_feet` to use the wall surface area formula.
- Update `calculate_gallons_required` to divide by 400 and apply `math.ceil` rounding.
