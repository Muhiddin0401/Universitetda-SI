// 9.1-topshiriq

// #include <windows.h>
// #include <iostream>
// #include <ostream>
// using namespace std;
// volatile int a[10];
// DWORD WINAPI thread(LPVOID)
// {
//     for (int i = 0; i < 10; i++)
//     {
//         a[i] = i + 1; Sleep(7);
//     }
//     return 0;
// }
// int main()
// {
//     int i;
//     HANDLE hThread;
//     DWORD IDThread;
//     cout << "Boshlangich massiv: "<< endl;
//     for (i = 0; i < 10; i++)
//     cout << a[i] <<' ';
//     cout << endl;
//     // massiv elementlarini tayorlaydigan oqimni yaratamiz
//     hThread = CreateThread(NULL, 0, thread, NULL, 0, &IDThread);
//     if (hThread == NULL) return GetLastError();
//     // main oqimi massiv elementlarini
//     cout << "Natijaviy massiv: ";
//     for (i = 0; i < 10; i++)
//     {
//         cout << a[i] << ' ' << flush; Sleep(11);
//     }
//     cout << endl;
//     CloseHandle(hThread);
//     return 0;
// }


// 9.2-topshiriq

#include <windows.h>
#include <iostream>
volatile int a[10];
using namespace std;
HANDLE hSemaphore;
DWORD WINAPI thread(LPVOID)
{
    for (int i = 0; i < 10; i++)
    {
        a[i] = i + 1;
        // bir element tayyor deb belgilaymiz
        ReleaseSemaphore(hSemaphore,1,NULL); Sleep(500);
    }
    return 0;
}
int main()
{
    int i;
    HANDLE hThread;
    DWORD IDThread;
    cout << "Massivni boshlang’ich holati: ";
    for (i = 0; i < 10; i++) cout << a[i] <<' ';
    cout << endl;
    // semafor yaratamiz
    hSemaphore=CreateSemaphore(NULL, 0, 10, NULL);
    if (hSemaphore == NULL) return GetLastError();
    // massiv elementlarini xisoblaydigan oqimni yaratamiz
    hThread = CreateThread(NULL, 0, thread, NULL, 0, &IDThread);
    if (hThread == NULL) return GetLastError();
    // main oqimi massiv elementlarini thread oqim tayyorlagandan song chiqaradi
    cout << "Natjaviy massiv: ";
    for (i = 0; i < 10; i++)
    {
        WaitForSingleObject(hSemaphore, INFINITE);
        cout << a[i] << " \a" << flush;
    }
    cout << endl;
    CloseHandle(hSemaphore);

    CloseHandle(hThread);
    return 0;
}