# Python Internship - Week 4 (Capstone + Practice Set)

## Capstone Project: Employee Data Analysis (Option 1)

`employee_analysis.py` uses Pandas to:
- load a CSV file (`employees.csv`)
- calculate the average salary and the employee count per department
- filter employees above a salary threshold (asked at run time)
- export the results to new CSV files: `high_salary_employees.csv` and `department_summary.csv`

`employees.csv` is a **sample dataset** (40 employees) so the project runs out of the box.
To use a Kaggle employee dataset, download it and run
`python employee_analysis.py path/to/your_file.csv` (it needs `department` and `salary` columns).

```bash
pip install pandas
python employee_analysis.py
```

## Practice Set (`practice_set/`)

| File | Task |
|------|------|
| `p1_contact_book.py` | Contact Book using a dictionary |
| `p2_calculator.py` | Simple calculator using functions |
| `p3_email_sender.py` | Personalized emails with `smtplib` (dry run unless credentials are set) |
| `p4_weather_app.py` | Weather app using the OpenWeather API (needs a free API key) |
| `p5_crypto_prices.py` | Live crypto prices using the CoinGecko API (no key needed) |

```bash
pip install requests
```

Email and API keys are read from environment variables, never written in the code.
See the comments at the top of `p3_email_sender.py` and `p4_weather_app.py`.
