#include <iostream>
#include <fstream>
#include <sstream>

using namespace std;

int normalize(int num) {
    return ((num % 100) + 100) % 100;
}

int main() {
    ifstream input("input.txt");
    string line;

    int cur = 50;
    int password = 0;

    while (getline(input, line)) {
        istringstream iss(line);
        char dir;
        int cnt;
        iss >> dir >> cnt;

        // dial
        if (dir == 'L') cur -= cnt;
        else cur += cnt;

        // normalize in between 0 and 99
        cur = normalize(cur);

        if (cur == 0) password++;
    }

    input.close();

    cout << password << endl;

    return 0;
}
