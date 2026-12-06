// 6.1-masala

// #include <windows.h>
// #include <iostream>
// using namespace std;DWORD WINAPI thread(LPVOID)
// {
//     int i, j;
//     for (j = 10; j < 20; ++j) {
//         // j sonni satrda chiqaramiz
//         for (i = 0; i < 10; ++i) {
//             cout << j << ' ' << flush; Sleep(15);
//         }
//         cout << endl;
//     }
//     return 0;
// }int main()
// {
//     int i, j; HANDLE hThread; DWORD IDThread;
//     hThread = CreateThread(NULL, 0, thread, NULL, 0, &IDThread);
//     if (hThread == NULL) return GetLastError();
//     for (j = 0; j < 10; ++j) {
//         for (i = 0; i < 10; ++i) { cout << j << ' ' << flush; Sleep(15); }
//         cout << endl;
//     }
//     // thread oqim o'z ishini tugatishini kutamiz
//     WaitForSingleObject(hThread, INFINITE);
//     return 0;
// }


// 6.2-masala

// #include <windows.h>
// #include <iostream>
// using namespace std;
// CRITICAL_SECTION cs;
// DWORD WINAPI thread(LPVOID) {
//     int i, j;
//     for (j = 10; j < 20; ++j) {
//         EnterCriticalSection(&cs); // kritik soxaga kirish
//         for (i = 0; i < 10; ++i) { cout << j << ' ' << flush; }
//         cout << endl;
//         LeaveCriticalSection(&cs); // kritik soxadan chiqish
//         Sleep(100);
//     }
//
//     return 0;
// }int main()
// {
//     int i, j;
//     HANDLE hThread;
//     DWORD IDThread;
//     // kritik soxa obyektni yaratilishi
//     InitializeCriticalSection(&cs);
//     //oqimni yaratilishi
//     hThread = CreateThread(NULL, 0, thread, NULL, 0, &IDThread);
//     if (hThread == NULL) return GetLastError();
//     for (j = 0; j < 10; ++j)
//     {
//         EnterCriticalSection(&cs); // kritik soxaga kirish
//         for (i = 0; i < 10; ++i) { cout << j << ' ' << flush; }
//
//         cout << endl;
//         LeaveCriticalSection(&cs); // kritik soxadan chiqish
//         Sleep(100);
//     }
//     // thread oqimi tugashini kutish
//     WaitForSingleObject(hThread, INFINITE);
//     // kritik soxani yopish
//     DeleteCriticalSection(&cs);
//     return 0;
// }


// 6.3-masala

// #include <windows.h>
// #include <iostream>
// using namespace std;
// void thread()
// {
//     int i;
//     for (i = 0; i < 100; ++i)
//     {
//         cout << i << ' ' << flush;
//         Sleep(10);
//     }
//     cout << endl;
// }int main()
// {
//     HANDLE hThread; DWORD dwThread;
//     hThread = CreateThread(NULL, 0, (LPTHREAD_START_ROUTINE)thread, NULL,
//       0, &dwThread);
//     if (hThread == NULL) return GetLastError();
//     if (WaitForSingleObject(hThread, INFINITE) != WAIT_OBJECT_0)
//     {
//         cout << "Ob’yektni kutish muvaffaqiyatsiz bo'ldi ." << endl;
//         cout << "Istalgan tugmani bosing." << endl;
//         cin.get();
//     }
//     CloseHandle(hThread);
//     return 0;
// }


// 6.4-masala

#include <windows.h>
#include <iostream>
using namespace std;
void thread_0()
{
    int i;
    for (i = 0; i < 10; ++i) { cout << i << ' ' << flush; Sleep(7); }
    cout << endl;
}void thread_1()
{
    int i;
    for (i = 10; i < 20; ++i) { cout << i << ' ' << flush; Sleep(7); }
    cout << endl;
}
int main()
{
    HANDLE hThread[3]; DWORD dwThread[2];
    hThread[0] = CreateThread(NULL, 0, (LPTHREAD_START_ROUTINE)thread_0,
      NULL, 0, &dwThread[0]);
    if (hThread[0] == NULL)
        return GetLastError();
    hThread[1] = CreateThread(NULL, 0, (LPTHREAD_START_ROUTINE)thread_1,
      NULL, 0, &dwThread[1]);
    if (hThread[1] == NULL)
        return GetLastError();
    if (WaitForMultipleObjects(2, hThread, TRUE, INFINITE) == WAIT_FAILED)
    {
        cout << "Ko'p ob'ektni kutish muvaffaqiyatsiz bo'ldi." << endl;
        cout << "Istalgan tugmani bosing." << endl;
        cin.get();
    }
    CloseHandle(hThread[0]);
    CloseHandle(hThread[1]);
    return 0;
}