# Car Manager System

#### Video Demo: https://www.youtube.com/watch?v=pYBk1zx0ut4

#### Description:

Car Manager System is a simple Python program that helps users manage a list of cars using a command-line menu.

Users can add new cars, update existing cars, remove cars, and view the list of cars. The program also allows sorting cars by their ID or price.

Each car has four properties: ID, Model, Color, and Price.

All car information is saved in a JSON file, so the data is still available when the program is started again.

### Features

- Add a new car with an automatically generated ID.
- Update car information.
- Remove a car.
- Display all cars.
- Sort cars by ID or price.
- Save and load data using JSON.
- Validate user inputs.

### How to Run

Install the required packages:

```bash
pip install -r requirements.txt
```

Run the program:

```bash
python project.py
```

### Project Structure

- `project.py`: Main program and menu options.
- `models/car.py`: Car class and input validation.
- `src/utils.py`: Helper functions.
- `src/display.py`: Menus and display functions.
- `src/storage.py`: Saving and loading data.
- `test_project.py`: Project tests.

### Design

The project follows an object-oriented approach using Python classes to represent cars and manage their information.

I separated the program into multiple modules, with each file responsible for a specific part of the application. This makes the code easier to read, understand, maintain, and extend.

JSON is used for persistent data storage, allowing car information to remain available even after the program is closed.

Input validation is also implemented to help prevent invalid data from being stored.