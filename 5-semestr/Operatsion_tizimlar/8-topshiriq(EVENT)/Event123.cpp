// 8.1-topshiriq

#include <windows.h>
#include <iostream>
using namespace std;
HANDLE hOutEvent, hAddEvent;
DWORD WINAPI thread(LPVOID)
{
    for (int i = 0; i < 10; ++i)
        if (i == 4)
        {
            SetEvent(hOutEvent);
            WaitForSingleObject(hAddEvent, INFINITE);
        }
    return 0;
}
int main()
{
    HANDLE hThread; DWORD IDThread;
    // avtomatik qayta o'rnatish nomlanmagan hodisalarni yaratamiz
    hOutEvent = CreateEvent(NULL, FALSE, FALSE, NULL);
    if (hOutEvent == NULL) return GetLastError();
    hAddEvent = CreateEvent(NULL, FALSE, FALSE, NULL);
    if (hAddEvent == NULL) return GetLastError();
    // thread oqimni yaratamiz
    hThread = CreateThread(NULL, 0, thread, NULL, 0, &IDThread);
    if (hThread == NULL) return GetLastError();
    // thread oqim o’z ishini yarmisini bajarishini kutamiz
    WaitForSingleObject(hOutEvent, INFINITE);
    // Xabarni beramiz
    cout << "Yarim ish bajarildi." << endl;
    cout << "Davom etish uchun Istalgan tugmani bosing." << endl;
    cin.get();
    // thread oqimga ishni davom etishga ruxsat beramiz
    SetEvent(hAddEvent);
    // thread oqim ishni tugatishini kutamiz
    WaitForSingleObject(hThread, INFINITE);
    // barcha yaratilgan deskriptorlarni yopamiz
    CloseHandle(hThread);
    CloseHandle(hOutEvent);
    CloseHandle(hAddEvent);
    cout << "Ish tugadi." << endl;
    system("pause");
    return 0;
    }


//8.2-topshiriq

// #include <windows.h>
// #include <iostream>
// using namespace std;
// HANDLE hOutEvent[2], hAddEvent;
//
// DWORD WINAPI thread_1(LPVOID) {
//     for (int i = 0; i < 100; ++i)
//         if (i == 50) {
//             SetEvent(hOutEvent[0]);
//             WaitForSingleObject(hAddEvent, INFINITE);
//         }
//     return 0;
// }
//
// DWORD CALLBACK thread_2(LPVOID) {
//     for (int i = 0; i < 100; ++i)
//         if (i == 50) {
//             SetEvent(hOutEvent[1]);
//             WaitForSingleObject(hAddEvent, INFINITE);
//         }
//     return 0;
// }
//
// int main() {
//     HANDLE hThread_1, hThread_2;
//     DWORD IDThread_1, IDThread_2;
//     // avtomatik qayta o’rnatish hodisalarni yaratamiz
//     hOutEvent[0] = CreateEvent(NULL, FALSE, FALSE, NULL);
//     if (hOutEvent[0] == NULL) return GetLastError();
//     hOutEvent[1] = CreateEvent(NULL, FALSE, FALSE, NULL);
//     if (hOutEvent[1] == NULL) return GetLastError();
//     // qo’l qayta o’rnatish hodisani yaratamiz
//     hAddEvent = CreateEvent(NULL, TRUE, FALSE, NULL);
//     if (hAddEvent == NULL) return GetLastError(); // oqimlarni yaratamiz
//     hThread_1 = CreateThread(NULL, 0, thread_1, NULL, 0, &IDThread_1);
//     if (hThread_1 == NULL) return GetLastError();
//     hThread_2 = CreateThread(NULL, 0, thread_2, NULL, 0, &IDThread_2);
//     if (hThread_2 == NULL) return GetLastError();
//     // oqimlarni sikl sanag’ich yarmiga kelishini kutamiz
//     WaitForMultipleObjects(2, hOutEvent, TRUE, INFINITE);
//     cout << "Yarim ish bajarildi." << endl;
//     cout << "Davom etish uchun Istalgan tugmani bosing." << endl;
//     cin.get(); // oqimlarga ishlasni davom etishga ruxsat beramiz
//     PulseEvent(hAddEvent);
//     // oqimlar yakunlashini kutamiz
//     WaitForSingleObject(hThread_1, INFINITE);
//     WaitForSingleObject(hThread_2, INFINITE);
//     // deskriptorlarni yopamiz
//     CloseHandle(hThread_1);
//     CloseHandle(hThread_2);
//     CloseHandle(hOutEvent[0]);
//     CloseHandle(hOutEvent[1]);
//     CloseHandle(hAddEvent);
//     cout << " Ish tugadi." << endl;
//     return 0;
// }


// 8.3-topshiriq

// #include <windows.h>
// #include <iostream>
// using namespace std;
//
// int main() {
//     HANDLE hInEvent;
//     wchar_t lpEventName[] = L"InEventName";
//     char c;
//
//     hInEvent = OpenEventW(EVENT_MODIFY_STATE, FALSE, lpEventName);
//     if (hInEvent == NULL) {
//         cout << "Event ochilmadi." << endl;
//         cout << "Istalgan tugmani bosing" << endl;
//         cin.get();
//         return GetLastError();
//     }
//
//     cout << "Istalgan belgini kiriting: ";
//     cin >> c;
//     cin.ignore(); // Bu yerda bu qo'shimcha kiritish in'zifri oldini olish uchun kerak
//
//     // Belgi kiritilganligi to'g'risida hodisa o'rnatamiz
//     if (!SetEvent(hInEvent)) {
//         cout << "SetEvent xatosi: " << GetLastError() << endl;
//     }
//
//     // Joriy jarayonda hodisani yopamiz
//     CloseHandle(hInEvent);
//
//     cout << "Istalgan tugmani bosing." << endl;
//     cin.get();
//
//     return 0;
// }