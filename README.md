# Grade Checker

- **Name:** Ama Ofosua Atakora Obuobisa
- **Cohort:** C
- **Brief:** Grade checker

## How to run main.py
Open main.py in Thonny or Google Colab and click Run. Enter three scores from 0 to 100 when asked.

## Live app
https://grade-scout-trio.lovable.app

## Test table
| # | Input | Python output | App output |
|---|---|---|---|
| 1 | 72, 58, 85 | B, D, A. Average 71.67. Passed all three. | Same |
| 2 | 50, 49, 100 | D, F, A. Average 66.33. Did not pass all three. | Same |
| 3 | 80, 79, 69 | A, B, C. Average 76.0. Passed all three. | Same |
| 4 | -5, 50, 50 | "Invalid score! Scores must be between 0 and 100." | Same |
| 5 | 100, 100, 100 | A, A, A. Average 100.0. Passed all three. | Same |

## Reflection
1. The app showed the same grade boundaries and the same invalid score message. The pass and fail results also appeared.
2. No. I ran the same five inputs in Python and in the app, including 80, 79, 69 and -5, and every result matched.
3. The AI added a "Please enter a number for every course" message for empty boxes, which my Python lacks. It was useful because it stopped the app breaking.
4. Students could use it to check which of three courses they passed and see their average. Before sharing, I'd make my Python handle typed letters instead of crashing.


