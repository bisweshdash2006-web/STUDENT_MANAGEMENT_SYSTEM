<p align="center">
  <img src="assets/logo.png" alt="Student Management System logo" width="520">
</p>

<p align="center">
  A simple Python console app to manage student records, with data saved locally in JSON.
</p>

## Features

- Add, view, update and delete students
- Search students by name
- Input validation (no empty fields, valid age)
- Data saved automatically in `students.json`
- Pure Python, no external dependencies
- Works on Windows, macOS and Linux

## Requirements

- Python 3.8 or newer

## How to Run

```bash
git clone https://github.com/<your-username>/student-management-system.git
cd student-management-system
python main.py
```

Or use the launcher scripts:

| OS | Command |
|----|---------|
| Windows | double-click `run.bat` |
| Linux / macOS | `./run.sh` |

## Build a Standalone App (optional)

| OS | Command | Output |
|----|---------|--------|
| Windows | `build_exe.bat` (uses the project icon) | `dist/StudentManagementSystem.exe` |
| Linux / macOS | `./build_exe.sh` | `dist/StudentManagementSystem` |

## Project Structure

```
student-management-system/
├── assets/
│   ├── logo.png
│   ├── icon.ico
│   ├── icon.png
│   └── icon_512.png
├── main.py
├── run.bat / run.sh
├── build_exe.bat / build_exe.sh
├── requirements.txt
├── LICENSE
└── README.md
```

## Sample Menu

```
--- Student Management System ---
1. Add Student
2. View Students
3. Update Student
4. Delete Student
5. Search Student
6. Exit
```

## Author

Created by **Biswesh Dash**

## License

Released under the [MIT License](LICENSE).
