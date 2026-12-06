// 10.1-topshiriq

// #include <windows.h>
// #include <iostream>
// using namespace std;
// volatile long n; //konteyner
// void producer()
// {
//     long goods = 0;
//     for (;;)
//     {
//         ++goods; // yangi son ishlab chiqaramiz
//         InterlockedExchange((long*)&n, goods); // sonni konteynerga joylaymiz
//         Sleep(150);
//     }
// }
// void consumer()
// {
//     long goods;
//     for (;;)
//     {
//         Sleep(400);
//         InterlockedExchange(&goods, n); // konteynerdan raqam chiqarib olamiz
//          cout << goods << "-goods istemol qilindi: " << endl;
//     }
// }
// int main()
// {
//     HANDLE hThread_p, hThread_c;
//     DWORD IDThread_p, IDThread_c;
//         cout << "Oqimni to’xtatish uchun istalgan tugmani bosing." << endl;
//     // oqimlarni yaratamiz
//      hThread_p = CreateThread(NULL, 0, (LPTHREAD_START_ROUTINE)producer,
//     NULL, 0, &IDThread_p);
//     if (hThread_p == NULL)
//         return GetLastError();
//     hThread_c = CreateThread(NULL, 0, (LPTHREAD_START_ROUTINE)consumer,
//     NULL, 0, &IDThread_c);
//     if (hThread_c == NULL)
//         return GetLastError();
//         cin.get();
//     // oqimlarni tuxtatamiz
//     TerminateThread(hThread_p, 0);
//     TerminateThread(hThread_c, 0);
//     // Oqimlar deskriptorlarni yopamiz
//      CloseHandle(hThread_c);
//     CloseHandle(hThread_p);
//     return 0;
// }


// 10.2-topshiriq

// #include <windows.h>
// #include <iostream>
// using namespace std;
// volatile long n; //konteyner
// void producer()
// {
//     long goods = 0;
//     for (;;)
//     {
//     ++goods; // yangi son ishlab chiqaramiz
//     InterlockedCompareExchange(&n, goods, 0);
//
//     Sleep(150);
//     }
// }
// void consumer()
// {
//     long goods;
//     for (;;)
//     {
//         Sleep(400);
//         goods = n; // konteynerdan sonni chiqarib olamiz
//          InterlockedExchange((LONG*)&n, 0); // konteynerni bo’shatamiz
//         cout << goods << " goods istemol qilindi: " << endl;
//     }
// }
// int main()
// {
//     HANDLE hThread_p, hThread_c;
//     DWORD IDThread_p, IDThread_c;
//     // oqimlarni yaratamiz
//     hThread_p = CreateThread(NULL, 0, (LPTHREAD_START_ROUTINE)producer,
//    NULL, 0, &IDThread_p);
//     if (hThread_p == NULL) return GetLastError();
//     hThread_c = CreateThread(NULL, 0, (LPTHREAD_START_ROUTINE)consumer,
//     NULL, 0, &IDThread_c);
//     if (hThread_c == NULL) return GetLastError();
//     system("pause");
//     // oqimlarni tuxtatamiz
//      TerminateThread(hThread_p, 0);
//     TerminateThread(hThread_c, 0);
//     // Oqimlar deskriptorlarni yopamiz
//      CloseHandle(hThread_c);
//     CloseHandle(hThread_p);
//     return 0;
// }


// 10.3-topshiriq

// #include <windows.h>
// #include <iostream>
// using namespace std;
// volatile long n; //konteyner
// void producer()
// {
//     for (;;)
//     {
//         InterlockedIncrement((long*)&n);
//         Sleep(150);
//     }
// }
// void consumer()
// {
//     long goods;
//     for (;;)
//     {
//         Sleep(400);
//         InterlockedExchange(&goods, n); // konteynerdan raqam chiqarib olamiz
//         cout << goods << " goods istemol qilindi: " << endl;
//        }
// }
// int main()
// {
//     HANDLE hThread_p, hThread_c;
//     DWORD IDThread_p, IDThread_c;
//     // oqimlarni yaratamiz
//      hThread_p = CreateThread(NULL, 0, (LPTHREAD_START_ROUTINE)producer,
//     NULL, 0, &IDThread_p);
//     if (hThread_p == NULL) return GetLastError();
//     hThread_c = CreateThread(NULL, 0, (LPTHREAD_START_ROUTINE)consumer,
//     NULL, 0, &IDThread_c);
//     if (hThread_c == NULL) return GetLastError();
//     system("pause");
//     // oqimlarni tuxtatamiz
//      TerminateThread(hThread_p, 0);
//     TerminateThread(hThread_c, 0);
//     // Oqimlar deskriptorlarni yopamiz
//      CloseHandle(hThread_c);
//     CloseHandle(hThread_p);
//     return 0;
// }


//10.4-topshiriq

// #include <windows.h>
// #include <iostream>
// using namespace std;
// volatile long n; //konteyner
// void producer()
// {
//     for (;;)
//     {
//         InterlockedExchangeAdd((long*)&n,10);
//         Sleep(150);
//     }
// }
// void consumer()
// {
//     long goods;
//     for (;;)
//     {
//         Sleep(400);
//         InterlockedExchange(&goods, n); // konteynerdan raqam chiqarib olamiz
//         cout << goods << " goods istemol qilindi: " << endl;
//     }
// }
// int main()
// {
//     HANDLE hThread_p, hThread_c;
//     DWORD IDThread_p, IDThread_c;
//     // oqimlarni yaratamiz
//     hThread_p = CreateThread(NULL, 0, (LPTHREAD_START_ROUTINE)producer,
//    NULL, 0, &IDThread_p);
//     if (hThread_p == NULL) return GetLastError();
//     hThread_c = CreateThread(NULL, 0, (LPTHREAD_START_ROUTINE)consumer,
//     NULL, 0, &IDThread_c);
//     if (hThread_c == NULL) return GetLastError();
//     system("pause");
//     // oqimlarni tuxtatamiz
//     TerminateThread(hThread_p, 0);
//     TerminateThread(hThread_c, 0);
//     // Oqimlar deskriptorlarni yopamiz
//     CloseHandle(hThread_c);
//     CloseHandle(hThread_p);
//     return 0;
// }
