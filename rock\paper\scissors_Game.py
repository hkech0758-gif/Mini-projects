#include <iostream>
#include <random>
using namespace std;

int main() {
	string choice;
	
	cout << "Hi, welcome in my simple game!\nnote : if you wanna to exit, just enter 'exit',\nAre you ready? let's Go!\n";
	
	int computer_score = 0;
	int player_score = 0;
	
	string words[] = {
		"rock",
		"scissors",
		"paper",
	};
	
	random_device rd;
	mt19937 gen(rd());
	
	uniform_int_distribution<int>
dist(0, 2);

		
	while (true) {
		
		cout << "Enter your choice [ rock, scissors or paper ]: ";
		cin >> choice;
		
		if (choice == "exit") {
			cout << "I win: " << computer_score << " times\n";
			cout << "You win: " << player_score << " times\n";
			cout << "Good bye, see you later!";
			break;
		}
			
		int index = dist(gen);
		
		if (choice == words[index]) {
			cout << "i shoose: " << words[index] << "\ndraw!\n";
		} else if (choice == "rock" and words[index] == "scissors") {
			cout << "i shoose: " << words[index] << "\nYou win!\n";
			player_score += 1;
		} else if (choice == "scissors" and words[index] == "rock") {
			cout << "i shoose: " << words[index] << "\nI win!\n";
			computer_score += 1;
		} else if (choice == "paper" and words[index] == "scissors") {
			cout << "i shoose: " << words[index] << "\nI win!\n";
			computer_score += 1;
		} else if (choice == "scissors" and words[index] == "paper") {
			cout << "i shoose: " << words[index] << "\nYou win!\n";
			player_score += 1;			
		} else if (choice == "rock" and words[index] == "paper") {
			cout << "i shoose: " << words[index] << "\nI win!\n";
			computer_score += 1;
		} else if (choice == "paper" and words[index] == "rock") {
			cout << "i shoose: " << words[index] <<"\nYou win!\n";
			player_score += 1;
		} else {
			cout << "please choose one of these: [paper, rock or scissors].\n";
		}
	}
	return 0;
}
