#include <windows.h>
#include <iostream>

using namespace std;

bool start_child_process(const wchar_t* app_name, PROCESS_INFORMATION &pi) {
    STARTUPINFOW si;
    ZeroMemory(&si, sizeof(si));
    si.cb = sizeof(si);
    ZeroMemory(&pi, sizeof(pi));

    // MUHIM: yoziladigan command line buffer
    wchar_t commandLine[260];
    wcscpy(commandLine, app_name);   // xavfsiz nusxa

    if (!CreateProcessW(
        NULL,
        commandLine,   // ENDI TO‘G‘RI
        NULL,
        NULL,
        FALSE,
        0,
        NULL,
        NULL,
        &si,
        &pi))
    {
        cout << "CreateProcessW xatosi: " << GetLastError() << endl;
        return false;
    }

    return true;
}


int main() {
    PROCESS_INFORMATION pi1, pi2;

    // 1-bola jarayon
    if (!start_child_process(L"proc5a.exe", pi1)) {
        return 1;
    }
    cout << "Jarayon 1 yaratildi. ID: " << pi1.dwProcessId << endl;

    // 2-bola jarayon
    if (!start_child_process(L"proc5b.exe", pi2)) {
        cout << "2-jarayon yaratilmadi. 1-jarayon tugatilmoqda...\n";
        TerminateProcess(pi1.hProcess, 1);
        WaitForSingleObject(pi1.hProcess, INFINITE);
        return 1;
    }
    cout << "Jarayon 2 yaratildi. ID: " << pi2.dwProcessId << endl;

    cout << "\nIkkala jarayon parallel ishlayapti...\n";
    cout << "Ixtiyoriy paytda 't' ni kiritib (keyin Enter), barcha jarayonlarni tugating.\n\n";

    char input_char;
    while (true) {
        cin >> input_char;
        if (input_char == 't') {
            cout << "\n't' kiritildi. Jarayonlarni tugatish...\n";
            break;
        }
        Sleep(100); // 100 ms (usleep analogi)
    }

    // Linux: kill(pid, SIGKILL)
    // Windows: TerminateProcess
    if (TerminateProcess(pi1.hProcess, 1)) {
        cout << "Jarayon 1 tugatish buyrug'i yuborildi." << endl;
    } else {
        cout << "Jarayon 1 ni tugatishda xatolik. Xato kodi: " << GetLastError() << endl;
    }

    if (TerminateProcess(pi2.hProcess, 1)) {
        cout << "Jarayon 2 tugatish buyrug'i yuborildi." << endl;
    } else {
        cout << "Jarayon 2 ni tugatishda xatolik. Xato kodi: " << GetLastError() << endl;
    }

    // Linux: waitpid
    // Windows analogi:
    WaitForSingleObject(pi1.hProcess, INFINITE);
    WaitForSingleObject(pi2.hProcess, INFINITE);

    cout << "\nIkkala jarayon ham tugatildi!\n";
    cout << "Jarayon 1 TerminateProcess orqali tugatildi.\n";
    cout << "Jarayon 2 TerminateProcess orqali tugatildi.\n";

    CloseHandle(pi1.hThread);
    CloseHandle(pi1.hProcess);
    CloseHandle(pi2.hThread);
    CloseHandle(pi2.hProcess);

    return 0;
}
