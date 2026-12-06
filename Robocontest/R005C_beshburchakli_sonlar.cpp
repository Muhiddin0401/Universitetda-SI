// R005C — Beshburchakli sonlar
// https://robocontest.uz/tasks/R005C

#include <iostream>

using namespace std;

int main() {
    int n;
    cin >> n;
    
    long long sum = 1;
    int a = 4;
    
    for (int i = 1; i < n; i++) {
        sum += a;
        a += 3;
    }
    
    cout << sum << endl;
    
    return 0;
}
