#include <iostream>
#include <string>
#include <cmath>

using namespace std;

int main() {
    int age;
    const int votingAge = 18;
    cout << "Enter your age: ";
    cin >> age;

    if (age >= votingAge) {
        cout << "You are eligible to vote." << endl;
    } else {
        cout << "You are not eligible to vote." << endl;
    }

    return 0;
}