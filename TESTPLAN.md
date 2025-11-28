# Test Plan - Paint Calculator.

## 1. Scope

This  test olan covers basic functional testing of the pain calcultor application.
The focus is on:
* Verifying the core pain calculation logic with unit tests.
* Verifying the main user flow in the broswer using Playwright end-to-end tests.

## 2. Unit tests

Location: tests/test_paint_api.py

covered areas:
* 'calculate_feet':
    - Uses wall surface area formula '((length * 2) + (width * 2)) * height' instead of room volume.
    - Example room 10 x 10 x 10 returns 400 square feet.
* 'calculate_gallons_required':
    -uses 400 sqft coverage per gallon.
    -rounds up to the next gallon when square feet are not an exact multiple of 400 (e.g. 401 sqft .. 2 gallons).   

How to run:

python -m untitest tests/test_paint_api.py

## 3. end-to-end tests

Location: 'end2end_tests/test_flow_paint.py'

Main scenario covered in this:
- Start the Flask app locally at 'http://127.0.0.1:9200'.
- On the first page, enter the number of rooms.
- On the dimensions page, enter length, width and heigth for a single room.
- Submit thr form and verify that the results page is displayed and shows total gallons information.

How to run:

1. Startt the applciation:

python paint_calculator/run.py

2. Ina second terminal window, run:

python end2end_tests/test_flow_paint.py

## 4. Bugs found and fixes

A more detailed description is in BUG_REPORT.md
Summary of fixes:

- calculate_feet previously used room volume; it was changed to use wall surface area ((length * 2) + (wideth * 2)) * height.
- calculate_gallons_required previously used 350 sqft and floor division; it was changed to use 400 sqft per gallon and to round up using math.ceil.