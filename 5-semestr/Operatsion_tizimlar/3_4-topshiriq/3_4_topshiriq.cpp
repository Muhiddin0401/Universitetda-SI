#include <windows.h>
#include <iostream>

using namespace std;

int main() {
    // 1-asosiy dastur (bola jarayon)
    wchar_t mainApp[] = L"proc4.exe";

    // 2-zaxira dastur (agar proc.exe topilmasa)
    wchar_t backupApp[] = L"notepad.exe";

    STARTUPINFOW si;
    PROCESS_INFORMATION pi;

    ZeroMemory(&si, sizeof(si));
    si.cb = sizeof(si);
    ZeroMemory(&pi, sizeof(pi));

    // 1. Avval proc.exe ishga tushiramiz
    if (!CreateProcessW(
            NULL,
            mainApp,
            NULL,
            NULL,
            FALSE,
            0,
            NULL,
            NULL,
            &si,
            &pi))
    {
        cout << "Asosiy dastur topilmadi. Zaxira dastur ishga tushirilmoqda...\n";
        ZeroMemory(&pi, sizeof(pi));

        if (!CreateProcessW(
                NULL,
                backupApp,
                NULL,
                NULL,
                FALSE,
                0,
                NULL,
                NULL,
                &si,
                &pi))
        {
            cout << "Ikkala dasturni ham ishga tushirib bo'lmadi!\n";
            cout << "Xato kodi: " << GetLastError() << endl;
            return 1;
        }
    }

    cout << "Jarayon ochildi!" << endl;
    cout << "Bola Jarayon ID: " << pi.dwProcessId << endl;
    cout << "\n't' (tugatish) kiritmaguningizcha, jarayon avtomatik tugamaydi.\n";
    cout << "Kiriting (keyin Enter): ";

    char input_char;
    while (true) {
        cin >> input_char;
        if (input_char == 't') {
            cout << "\n't' kiritildi. Jarayonni tugatish...\n";
            break;
        }
        cout << "Kutish... 't' ni kiriting: ";
    }

    // 2. Linux: kill(pid, SIGKILL)
    // Windows: TerminateProcess
    if (TerminateProcess(pi.hProcess, 1)) {
        cout << "\nJarayon majburiy ravishda tugatildi!" << endl;
    } else {
        cout << "Jarayonni tugatishda xatolik. Ehtimol oldin tugagan.\n";
        cout << "Xato kodi: " << GetLastError() << endl;
    }

    // 3. Linux: waitpid
    // Windows analogi:
    WaitForSingleObject(pi.hProcess, INFINITE);

    CloseHandle(pi.hThread);
    CloseHandle(pi.hProcess);

    cout << "Dastur tugadi." << endl;
    return 0;
}
