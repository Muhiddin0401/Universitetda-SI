#include <iostream>
#include <windows.h>
using namespace std;

int main() {
    cout << "Men proc5b.exe bola jarayonman. PID: "
         << GetCurrentProcessId() << endl;

    while (true) {
        Sleep(1000);
        cout << "proc5b.exe ishlayapti...\n";
    }
    return 0;
}
