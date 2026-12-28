
#include <iostream>
#include <cstdlib>
#include <ctime>
using namespace std;

int main() {
    int secretNumber;
    int guess;
    int attempts = 0;

    srand(time(0));
    secretNumber = rand() % 100 + 1;

    cout << "============================\n";
    cout << " RATEMO TECH GUESSING GAME\n";
    cout << "============================\n";

    cout << "I'm thinking of a number between 1 and 100.\n";
    cout << "Try to guess it!\n";

    do {
        cout << "\nEnter your guess: ";
        cin >> guess;

        attempts++;

        if (guess < 1 || guess > 100) {
            cout << "Please enter a number between 1 and 100.\n";
        }
        else if (guess < secretNumber) {
            cout << "Too low! Try a higher number.\n";
        }
        else if (guess > secretNumber) {
            cout << "Too high! Try a lower number.\n";
        }
        else {
            cout << "\nCongratulations! You guessed correctly!\n";
            cout << "Attempts used: " << attempts << endl;
        }

    } while (guess != secretNumber);

    cout << "\nThank you for playing Ratemo Tech!\n";

    return 0;
}
