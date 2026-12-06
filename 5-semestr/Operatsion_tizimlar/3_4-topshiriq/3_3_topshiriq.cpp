#include <windows.h>
#include <iostream>

using namespace std;

int main() {
    // Linux: /usr/bin/gnome-text-editor
    // Windows analogi: notepad.exe
    wchar_t app[] = L"notepad.exe";

    STARTUPINFOW si;
    PROCESS_INFORMATION pi;

    ZeroMemory(&si, sizeof(si));
    si.cb = sizeof(si);

    ZeroMemory(&pi, sizeof(pi));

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
        cout << "Xato kodi: " << GetLastError() << endl;
        return 0;
    }

    cout << "Yangi jarayon muvaffaqiyatli yaratildi!" << endl;
    cout << "Jarayon ID: " << pi.dwProcessId << endl;

    // Linux: waitpid(pid, &status, 0)
    // Windows analogi:
    WaitForSingleObject(pi.hProcess, INFINITE);

    cout << "Jarayon yakunlandi." << endl;
    cout << "Tugatish uchun Enter bosing..." << endl;
    cin.get();

    CloseHandle(pi.hThread);
    CloseHandle(pi.hProcess);

    return 0;
}
