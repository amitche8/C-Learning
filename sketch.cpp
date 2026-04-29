#include <iostream>
#include <string>
#include <cmath>

using namespace std;

int main() {
    const int votingAge = 18;
    const int retirementAge = 80;
    int age;

    cout << "Type in your age: ";
    cin >> age;

    if (age >= votingAge && age < retirementAge) {
        cout << "You are eligible to vote." << endl;
    } else if (age >= retirementAge) {
        cout << "You are eligible to vote and can also consider retirement." << endl;
    } else {
        cout << "You are not eligible to vote." << endl;
    }

    return 0;
}