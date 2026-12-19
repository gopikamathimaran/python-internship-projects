# Interactive Calculator & Unit Converter

A beginner friendly python project that performs basic arithmetic operations and unit conversions.
This project is built using python functions,loops,conditional statements and input validation.

## Features
   -Addition,Subtraction,Multiplication, and Division
   -Kilometres to Miles conversion
   -Celsius to fahrenheit conversion
   -Kilograms to pounds conversion
   -Input validation using try-except
   -Handles division by Zero
   -Menu-driven program with continuous execution

## Technologies Used
   -Python 3
   -Visual Studio Code
   -Github
   
## How To Run
     1.Install Python on your computer.
     2.Download or clone this repository.
     3.Open the project folder in VS code.
     4.Open the terminal.
     5.Run the following command:

    '''bash
    py calculator.py

## Sample Output
Welcome to My Calculator!

1.Addition
2.Subtraction
3.Multiplication
4.Division
5.Unit conversion
6.Quit

## Project Screenshot
![Calculator Output](calculator.png)

Enter your choice(1-6):1
Enter first number: 10
Enter second number: 20
Result: 30.0



     ---
---

Project 02 – Number Guessing Game & Word Counter

Description

This is a beginner-friendly Python project that combines a Number Guessing Game and a Word Counter in one application. It helps users understand random number generation, loops, functions, file handling, and word frequency analysis.

Features

- Generates a random number between 1 and 100.
- Provides 10 attempts to guess the number.
- Displays hints such as Too High and Too Low.
- Includes an attempt counter and scoring system.
- Tracks the best score during replay.
- Reads text from a sample text file.
- Counts total words and unique words.
- Displays the top 10 most frequently used words.
- Handles missing text files.

Technologies Used

- Python 3
- Random Module
- String Module
- Collections (Counter)
- OS Module
- File Handling
- VS Code

How to Run

1. Install Python 3.
2. Download or clone this repository.
3. Open the project folder in VS Code.
4. Make sure "sample.txt" is in the same folder as the Python file.
5. Open the terminal.
6. Run the following command:

python number_guessing_word_counter.py

7. Select an option from the main menu:
   - 1 – Number Guessing Game
   - 2 – Word Counter
   - 3 – Exit

Sample Output

Number Guessing Game:

- Enter a number between 1 and 100.
- The program displays Too High or Too Low.
- When the correct number is guessed, it displays the final score.

Word Counter:

- Displays total words.
- Displays unique words.
- Displays the top 10 most common words.


Project 3 – Personal Expense Tracker with CSV

Description

The Personal Expense Tracker is a simple Python application used to record and manage daily expenses. It stores expense details in a CSV file and displays total expenses by category.

Features

- Add daily expenses.
- View all recorded expenses.
- Filter expenses by category and month.
- Calculate total expenses for each category.
- Display the grand total.
- Find the biggest single expense.
- Save expense records permanently in a CSV file.

Technologies Used

- Python 3
- CSV Module
- Datetime Module

CSV File Details

The program stores expense information in "expenses.csv".

Fields:

- Date
- Category
- Description
- Amount

How to Run

1. Install Python 3.
2. Open the project folder.
3. Open the terminal.
4. Run the following command:

py personal_expense_tracker.py

5. Select an option from the menu.

Learning Outcome

Through this project, I learned how to read and write CSV files, validate user input, filter records, calculate category-wise totals, and manage data using Python.




Project 4 – Web Scraper for Headlines & Quotes

Description

This project is a Python web scraper that collects quotes, authors, and tags from a practice website. It saves the collected data in JSON and text files.

Features

- Fetch data from a public website.
- Extract quotes, authors, and tags.
- Collect quotes from multiple pages.
- Save data in JSON format.
- Save data in readable text format.
- Display total quotes collected.
- Find the most quoted author and most common tag.
- Handle website connection errors.

Technologies Used

- Python 3
- Requests
- BeautifulSoup
- JSON Module

Data Source

Website: https://quotes.toscrape.com

This website is created for practicing web scraping.

Output Files

- quotes.json
- quotes.txt

How to Run

1. Install Python 3.
2. Install required packages:

py -m pip install requests beautifulsoup4

3. Open the project folder in VS Code.
4. Run the following command:

py scraper.py

Learning Outcome

Through this project, I learned how to send HTTP requests, inspect HTML elements, extract website data using BeautifulSoup, handle multiple pages, and save data in JSON and text formats.

I also learned the importance of polite and legal web scraping.
