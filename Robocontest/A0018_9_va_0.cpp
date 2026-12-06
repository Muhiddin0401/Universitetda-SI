// A0018 — 9 & 0
// https://robocontest.uz/tasks/A0018

#include <iostream>
#include <queue>

using namespace std;

void solve() {
    long long n;
    cin >> n;
    
    if (n % 3 == 0) n /= 3;
    if (n % 3 == 0) n /= 3;
    
    queue<long long> q;
    q.push(1);
    
    while (!q.empty()) {
        long long curr = q.front();
        q.pop();
        
        if (curr % n == 0) {
            cout << curr * 9 << "\n";
            return;
        }
        q.push(curr * 10);
        q.push(curr * 10 + 1);
    }
}

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    
    int t;
    cin >> t;
    while (t--) {
        solve();
    }
    
    return 0;
}
