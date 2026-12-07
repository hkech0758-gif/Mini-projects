#include <iostream>
#include <random>
using namespace std;

int main() {
	string name;
	int attemps = 0;
	int guess;
	int choice;
	
	cout << "Enter your name: ";
	cin >> name;
	
	cout << "Hi 👋 " << name << " Welcome to my simple guessing game 🎮 !\nI will shoose a number between 1 -> 100, and you have to guess the number.\nAre you ready? Let's Go!\n";
	
	random_device rd;
    mt19937 gen(rd());
    uniform_int_distribution<int> dist(1, 100);   // من 1 لـ 10
    choice = dist(gen);
	
	while (true) {
		cout << "Guess the number: ";
    	cin >> guess;
    	
		if (guess == choice) {
			cout << "Congratulations 🎉 ! you win!\n";
			cout << "You took: " << attemps << " attemps To find the number: " << choice;
			break;
		} else if (guess > choice) {
			cout << "Too big! try again\n";
			attemps += 1;
		} else {
			cout << "Too small! try again\n";
			attemps +=1;
		}
	}
	return 0;
}
