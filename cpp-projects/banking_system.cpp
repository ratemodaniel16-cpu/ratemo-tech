
#include <iostream>
#include <iomanip>
using namespace std;

int main() {
    double balance = 1000.00;
    double amount;
    int choice;

    cout << fixed << setprecision(2);

    do {
        cout << "\n============================\n";
        cout << " RATEMO TECH BANKING SYSTEM\n";
        cout << "============================\n";

        cout << "1. Check Balance\n";
        cout << "2. Deposit Money\n";
        cout << "3. Withdraw Money\n";
        cout << "4. Exit\n";

        cout << "\nChoose an option: ";
        cin >> choice;

        switch (choice) {
            case 1:
                cout << "\nYour balance is: KSh "
                     << balance << endl;
                break;

            case 2:
                cout << "\nEnter deposit amount: KSh ";
                cin >> amount;

                if (amount > 0) {
                    balance += amount;
                    cout << "Deposit successful!\n";
                    cout << "New balance: KSh "
                         << balance << endl;
                } else {
                    cout << "Invalid deposit amount.\n";
                }
                break;

            case 3:
                cout << "\nEnter withdrawal amount: KSh ";
                cin >> amount;

                if (amount <= 0) {
                    cout << "Invalid withdrawal amount.\n";
                }
                else if (amount > balance) {
                    cout << "Insufficient funds!\n";
                }
                else {
                    balance -= amount;
                    cout << "Withdrawal successful!\n";
                    cout << "Remaining balance: KSh "
                         << balance << endl;
                }
                break;

            case 4:
                cout << "\nThank you for using Ratemo Tech Bank!\n";
                break;

            default:
                cout << "\nInvalid option. Try again.\n";
        }

    } while (choice != 4);

    return 0;
}
