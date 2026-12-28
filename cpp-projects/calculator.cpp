
#include <iostream>
using namespace std;

int main() {
    double num1, num2;
    char operation;

    cout << "============================\n";
    cout << "     RATEMO TECH CALCULATOR\n";
    cout << "============================\n";

    cout << "Enter first number: ";
    cin >> num1;

    cout << "Enter an operator (+, -, *, /): ";
    cin >> operation;

    cout << "Enter second number: ";
    cin >> num2;

    cout << "\nResult: ";

    switch (operation) {
        case '+':
            cout << num1 + num2;
            break;

        case '-':
            cout << num1 - num2;
            break;

        case '*':
            cout << num1 * num2;
            break;

        case '/':
            if (num2 != 0) {
                cout << num1 / num2;
            } else {
                cout << "Error: Division by zero is not allowed.";
            }
            break;

        default:
            cout << "Invalid operator.";
    }

    cout << "\n\nThank you for using Ratemo Tech Calculator!\n";

    return 0;
}
