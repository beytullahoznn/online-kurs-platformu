# Online Course Platform

This project is an online course platform built using PyQt6. It provides a modern interface for users to browse and register for various courses. The application is designed to be responsive and user-friendly, featuring styled course cards displayed in a grid layout.

## Project Structure

```
online-course-platform
├── src
│   ├── main.py               # Entry point of the application
│   ├── ui
│   │   ├── main_window.py     # Main window layout and course display
│   │   └── course_card.py      # Individual course card representation
│   ├── models
│   │   ├── course.py          # Course entity definition
│   │   └── user.py            # User entity definition
│   └── database.py            # Database interaction methods
├── requirements.txt           # Project dependencies
└── README.md                  # Project documentation
```

## Installation

To set up the project, follow these steps:

1. Clone the repository:
   ```
   git clone <repository-url>
   cd online-course-platform
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage

To run the application, execute the following command:

```
python src/main.py
```

This will launch the online course platform, allowing users to browse available courses and register for them.

## Features

- **Responsive Design**: The application adapts to different screen sizes, ensuring a seamless user experience.
- **Course Cards**: Each course is represented by a styled card that includes essential information such as the course name, instructor, duration, rating, and a description.
- **User Registration**: Users can register for courses directly from the course cards.

## Contributing

Contributions are welcome! If you have suggestions or improvements, please create a pull request or open an issue.

## License

This project is licensed under the MIT License. See the LICENSE file for more details.