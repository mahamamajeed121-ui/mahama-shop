#include <iostream>
using namespace std;

int main(){
    int choice;
    int quantity;
    int price = 0;
    string item = "";

    cout << "Welcome to Mahama Shop!" << endl;
    cout << "1. Shoes - 50" << endl;
    cout << "2. Shirt - 30" << endl;
    cout << "3. Cap - 20" << endl;

    cout << "What do you want to buy? Type 1, 2 or 3: ";
    cin >> choice;

    if(choice == 1){
        item = "Shoes";
        price = 50;
    } else if(choice == 2){
        item = "Shirt";
        price = 30;
    } else if(choice == 3){
        item = "Cap";
        price = 20;
    }

    cout << "How many " << item << " do you want? ";
    cin >> quantity;

    int total = price * quantity;

    cout << "----------------" << endl;
    cout << "Item: " << item << endl;
    cout << "Price: " << price << endl;
    cout << "Quantity: " << quantity << endl;
    cout << "Total to pay: " << total << endl;
    cout << "----------------" << endl;
    cout << "Please pay " << total << " with PayTin" << endl;
    cout << "Thank you!" << endl;

    return 0;
