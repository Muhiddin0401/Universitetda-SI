#include <iostream>
#include <windows.h>
using namespace std;

int main() {
    cout << "Men proc5a.exe bola jarayonman. PID: "
         << GetCurrentProcessId() << endl;

    while (true) {
        Sleep(1000);
        cout << "proc5a.exe ishlayapti...\n";
    }
    return 0;
}
