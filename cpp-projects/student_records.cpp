
#include <iostream>
#include <vector>
#include <string>
using namespace std;

struct Student {
    string name;
    string admission;
    string studentClass;
};

int main() {
    vector<Student> students;
    int choice;

    do {
        cout << "\n============================\n";
        cout << " RATEMO TECH STUDENT RECORDS\n";
        cout << "============================\n";
        cout << "1. Register Student\n";
        cout << "2. View Students\n";
        cout << "3. Search Student\n";
        cout << "4. Delete Student\n";
        cout << "5. Exit\n";
        cout << "Choose an option: ";

        if (!(cin >> choice)) {
            cout << "Invalid input. Please enter a number.\n";
            cin.clear();
            cin.ignore(10000, '\n');
            continue;
        }

        if (choice == 1) {
            Student s;

            cout << "Enter student name: ";
            getline(cin >> ws, s.name);

            cout << "Enter admission number: ";
            getline(cin, s.admission);

            bool exists = false;

          for (int i = 0; i < static_cast<int>(students.size()); i++) {
    if (students[i].admission == s.admission) {
        exists = true;
        break;
    }
}
            if (exists) {
                cout << "Admission number already exists!\n";
            } else {
                cout << "Enter class: ";
                getline(cin, s.studentClass);

                students.push_back(s);
                cout << "Student registered successfully!\n";
            }
        }

        else if (choice == 2) {
            if (students.empty()) {
                cout << "No students registered yet.\n";
            } else {
                cout << "\n--- STUDENT LIST ---\n";

                for (size_t i = 0; i < students.size(); i++) {
                    cout << "\nStudent " << i + 1 << endl;
                    cout << "Name: " << students[i].name << endl;
                    cout << "Admission: " << students[i].admission << endl;
                    cout << "Class: " << students[i].studentClass << endl;
                }
            }
        }

        else if (choice == 3) {
            string admission;
            bool found = false;

            cout << "Enter admission number: ";
            getline(cin >> ws, admission);

          for (int i = 0; i < static_cast<int>(students.size()); i++) {
    if (students[i].admission == admission) {
        cout << "\nStudent found!\n";
        cout << "Name: " << students[i].name << endl;
        cout << "Admission: " << students[i].admission << endl;
        cout << "Class: " << students[i].studentClass << endl;

        found = true;
        break;
    }
}

            if (!found) {
                cout << "Student not found.\n";
            }
        }

        else if (choice == 4) {
            string admission;
            bool found = false;

            cout << "Enter admission number to delete: ";
            getline(cin >> ws, admission);

            for (size_t i = 0; i < students.size(); i++) {
                if (students[i].admission == admission) {
                    students.erase(students.begin() + i);
                    cout << "Student deleted successfully!\n";
                    found = true;
                    break;
                }
            }

            if (!found) {
                cout << "Student not found.\n";
            }
        }

        else if (choice == 5) {
            cout << "Exiting Student Records System...\n";
        }

        else {
            cout << "Invalid choice. Try again.\n";
        }

    } while (choice != 5);

    return 0;
}
