#include <iostream>
#include <fstream>
#include <sstream>

using namespace std;

int normalize(int num) {
    return ((num % 100) + 100) % 100;
}

int main() {
    ifstream input("input.txt");
    ofstream debug("debug.txt");
    string line;

    int cur = 50;
    int password1 = 0;
    int password2 = 0;

    while (getline(input, line)) {
        istringstream iss(line);
        char dir;
        int cnt;
        iss >> dir >> cnt;

        // difference bigger than 99
        password2 += cnt / 100;
        // update cnt that does not include any returns
        cnt = cnt % 100;
        
        // back up previous
        int prev_cur = cur;

        // dial
        if (dir == 'L') cur -= cnt;
        else cur += cnt;

        // difference smaller than 100
        if (prev_cur != 0 && ((dir == 'R' && cur > 100) || (dir == 'L' && cur < 0))) password2++;

        // normalize in between 0 and 99
        cur = normalize(cur);

        if (cur == 0 && cnt != 0) password1++;
    }

    input.close();

    cout << password1 + password2 << endl;

    return 0;
}
