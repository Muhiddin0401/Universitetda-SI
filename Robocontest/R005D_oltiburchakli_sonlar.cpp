// R005D — Oltiburchakli sonlar
// https://robocontest.uz/tasks/R005D

#include <iostream>

using namespace std;

int main() {
    int n;
    cin >> n;
    
    long long sum = 1;
    int a = 5;
    
    for (int i = 1; i < n; i++) {
        sum += a;
        a += 4;
    }
    
    cout << sum << endl;
    
    return 0;
}
