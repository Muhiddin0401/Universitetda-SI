// 3.1-topshiriq

#include <windows.h>
#include <iostream>

using namespace std;

int main() {
    // Ishga tushiriladigan dastur (proc.exe bo‘lishi kerak!)
    wchar_t app[] = L"proc.exe";

    STARTUPINFOW si;
    PROCESS_INFORMATION pi;

    ZeroMemory(&si, sizeof(si));
    si.cb = sizeof(si);

    ZeroMemory(&pi, sizeof(pi));

    // Yangi jarayon yaratish (fork + execl o‘rniga)
    if (!CreateProcessW(
        NULL,       // exe nomi command line ichidan olinadi
        app,        // ishga tushiriladigan dastur
        NULL,
        NULL,
        FALSE,
        0,
        NULL,
        NULL,
        &si,
        &pi
    )) {
        cout << "Yangi jarayon yaratilmadi." << endl;
        return 0;
    }

    cout << "Yangi jarayon muvaffaqiyatli yaratildi!" << endl;
    cout << "Jarayon ID: " << pi.dwProcessId << endl;

    // waitpid o‘rniga
    WaitForSingleObject(pi.hProcess, INFINITE);

    cout << "Jarayon yakunlandi." << endl;
    cout << "Tugatish uchun Enter bosing..." << endl;
    cin.get();

    // Resurslarni yopish
    CloseHandle(pi.hThread);
    CloseHandle(pi.hProcess);

    return 0;
}
