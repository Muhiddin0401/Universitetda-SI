//3.2-topshiriq

#include <windows.h>
#include <iostream>

using namespace std;

int main() {
    wchar_t commandLine[] =
        L"proc2.exe Salom OS_darsi 2025_yil";

    STARTUPINFOW si;
    PROCESS_INFORMATION pi;

    ZeroMemory(&si, sizeof(si));
    si.cb = sizeof(si);

    ZeroMemory(&pi, sizeof(pi));

    cout << ">>> Bola Jarayon Yaratilmoqda, CreateProcessW chaqirilmoqda..." << endl;

    if (!CreateProcessW(
        NULL,               // exe nomi commandLine ichidan olinadi
        commandLine,        // exe + argumentlar
        NULL,
        NULL,
        FALSE,
        0,
        NULL,
        NULL,
        &si,
        &pi
    )) {
        cout << "CreateProcessW xatosi! Bola dastur ishga tushmadi." << endl;
        cout << "Xato kodi: " << GetLastError() << endl;
        return 1;
    }

    cout << "--- Ota Jarayon Ishlamoqda ---" << endl;
    cout << "Yaratilgan Bola Jarayon ID: " << pi.dwProcessId << endl;

    // waitpid o‘rniga
    WaitForSingleObject(pi.hProcess, INFINITE);

    cout << "\nOta Jarayon: Bola jarayon tugashini kutdi." << endl;
    cout << "Dastur tugadi." << endl;

    CloseHandle(pi.hThread);
    CloseHandle(pi.hProcess);

    return 0;
}
