#include <iostream>
#include <windows.h>

using namespace std;

int main() {
    cout << "Men bola jarayonman (proc.exe)!" << endl;
    cout << "Ota jarayon tugatmaguncha ishlayveraman..." << endl;
    cout << "PID: " << GetCurrentProcessId() << endl;

    // Cheksiz ishlovchi jarayon (ota 't' bosganda o‘ldiriladi)
    while (true) {
        Sleep(1000); // 1 soniyada bir marta kutadi
        cout << "Bola jarayon ishlayapti..." << endl;
    }

    return 0;
}
