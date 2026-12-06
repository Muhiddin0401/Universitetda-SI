// 1.1-topshiriq

// #include <windows.h>
// #include <iostream>
// using namespace std;
//
// int n = 0;   // Boshlang‘ich qiymat berildi
//
// DWORD WINAPI Add(LPVOID param)
// {
//     int* pValue = (int*)param;   // Pointerni int pointerga aylantiramiz
//     cout << "Oqim ishni boshladi" << endl;
//
//     n += *pValue;                // Qiymatni o‘qiymiz
//
//     cout << "Oqim ishni yakunladi." << endl;
//     return 0;
// }
// int main()
// {
//     int inc = 10;
//     HANDLE hThread;
//     DWORD IDThread;
//
//     cout << "n = " << n << endl;
//
//     // inc o'zgaruvchisining ADDRESSini yuboramiz
//     hThread = CreateThread(NULL, 0, Add, &inc, 0, &IDThread);
//
//     if (hThread == NULL) return GetLastError();
//
//     WaitForSingleObject(hThread, INFINITE);
//     CloseHandle(hThread);
//
//     cout << "n = " << n << endl;
//
//     return 0;
// }


// 1.2-topshiriq

// #include <windows.h>
// #include <iostream>
// #include <atomic>
// using namespace std;
//
// atomic<UINT> cnt{0};   // Oqim xavfsiz o'zgaruvchi
//
// DWORD WINAPI threadFunc(LPVOID)
// {
//     for (;;) {
//         ++cnt;
//         Sleep(100);
//     }
//     return 0;
// }
//
// int main()
// {
//     HANDLE hThread;
//     DWORD IDThread;
//     char c;
//
//     hThread = CreateThread(NULL, 0, threadFunc, NULL, 0, &IDThread);
//     if (hThread == NULL) return GetLastError();
//
//     cout << "Oqimni tugatish va natijani ko`rish: 'y', aks holda boshqa belgi kiriting: ";
//     cin >> c;
//
//     if (c == 'y') {
//         cout << "count = " << cnt << endl;
//     }
//
//     // test uchun majburiy o'chirish — yaxshi amaliyot emas
//     TerminateThread(hThread, 0);
//
//     CloseHandle(hThread);
//     return 0;
// }


// 1.3-topshiriq

// #include <windows.h>
// #include <iostream>
// using namespace std;
//
// volatile UINT nCount;
//
// DWORD WINAPI thread(LPVOID) {
//     for(;;) {
//         nCount++;
//         Sleep(100);
//     }
//     return 0;
// }
//
// int main() {
//     HANDLE hThread;
//     DWORD IDThread;
//     DWORD dwCount;
//     char c;
//
//     hThread = CreateThread(NULL, 0, thread, NULL, 0, &IDThread);
//     if (hThread == NULL) return GetLastError();
//
//     for (;;) {
//         cout << "\nKiriting: " << endl;
//         cout << "\t'n' - chiqish" << endl;
//         cout << "\t'y' - sonni ko`rish" << endl;
//         cout << "\t's' - oqimni to‘xtatish" << endl;
//         cout << "\t'r' - oqimni qayta ishga tushirish" << endl;
//         cin >> c;
//
//         if (c == 'n') break;
//
//         switch (c) {
//             case 'y':
//                 cout << "count = " << nCount << endl;
//                 break;
//             case 's':
//                 dwCount = SuspendThread(hThread);
//                 cout << "Thread suspend count = " << dwCount << endl;
//                 break;
//             case 'r':
//                 dwCount = ResumeThread(hThread);
//                 cout << "Thread resume count = " << dwCount << endl;
//                 break;
//             default:
//                 cout << "Noto`g`ri buyruq!" << endl;
//                 break;
//         }
//     }
//
//     TerminateThread(hThread, 0);
//     CloseHandle(hThread);
//     return 0;
// }


// 1.4 - topshiriq

// #include <windows.h>
// #include <iostream>
// using namespace std;
//
// volatile UINT nCount1 = 0;
// volatile UINT nCount2 = 0;
//
// DWORD WINAPI thread1(LPVOID) {
//     for(;;) {
//         nCount1++;
//         Sleep(100);
//     }
//     return 0;
// }
//
// DWORD WINAPI thread2(LPVOID) {
//     for(;;) {
//         nCount2++;
//         Sleep(150);
//     }
//     return 0;
// }
//
// int main() {
//     HANDLE hThread1, hThread2;
//     DWORD IDThread1, IDThread2;
//     DWORD dwCount;
//     char c;
//
//     cout << "=== Ikki oqimni boshqarish dasturi ===" << endl;
//
//     // Ikkala oqimni yaratish
//     hThread1 = CreateThread(NULL, 0, thread1, NULL, 0, &IDThread1);
//     hThread2 = CreateThread(NULL, 0, thread2, NULL, 0, &IDThread2);
//
//     if (hThread1 == NULL || hThread2 == NULL) {
//         cout << "Xatolik! Oqimlar yaratilmadi." << endl;
//         return GetLastError();
//     }
//
//     cout << "Oqim 1 yaratildi! ID: " << IDThread1 << endl;
//     cout << "Oqim 2 yaratildi! ID: " << IDThread2 << endl;
//
//     for (;;) {
//         cout << "\nTanlang: " << endl;
//         cout << "\t'n' - chiqish" << endl;
//         cout << "\t'v' - ikkala oqim sonini ko'rish" << endl;
//         cout << "\t'1' - 1-oqimni to'xtatish" << endl;
//         cout << "\t'2' - 2-oqimni to'xtatish" << endl;
//         cout << "\t'3' - 1-oqimni qayta ishga tushirish" << endl;
//         cout << "\t'4' - 2-oqimni qayta ishga tushirish" << endl;
//         cout << "\t'a' - ikkala oqimni to'xtatish" << endl;
//         cout << "\t'b' - ikkala oqimni qayta ishga tushirish" << endl;
//         cin >> c;
//
//         if (c == 'n') break;
//
//         switch (c) {
//         case 'v':
//             cout << "Oqim 1 count = " << nCount1 << endl;
//             cout << "Oqim 2 count = " << nCount2 << endl;
//             break;
//
//         case '1':
//             dwCount = SuspendThread(hThread1);
//             cout << "Oqim 1 to'xtatildi. Suspend count = " << dwCount << endl;
//             break;
//
//         case '2':
//             dwCount = SuspendThread(hThread2);
//             cout << "Oqim 2 to'xtatildi. Suspend count = " << dwCount << endl;
//             break;
//
//         case '3':
//             dwCount = ResumeThread(hThread1);
//             cout << "Oqim 1 qayta ishga tushirildi. Resume count = " << dwCount << endl;
//             break;
//
//         case '4':
//             dwCount = ResumeThread(hThread2);
//             cout << "Oqim 2 qayta ishga tushirildi. Resume count = " << dwCount << endl;
//             break;
//
//         case 'a':
//             SuspendThread(hThread1);
//             SuspendThread(hThread2);
//             cout << "Ikkala oqim to'xtatildi!" << endl;
//             break;
//
//         case 'b':
//             ResumeThread(hThread1);
//             ResumeThread(hThread2);
//             cout << "Ikkala oqim qayta ishga tushirildi!" << endl;
//             break;
//
//         default:
//             cout << "Noto'g'ri buyruq!" << endl;
//             break;
//         }
//     }
//
//     TerminateThread(hThread1, 0);
//     TerminateThread(hThread2, 0);
//     CloseHandle(hThread1);
//     CloseHandle(hThread2);
//
//     cout << "Dastur tugadi." << endl;
//     cout << "Oqim 1 jami count = " << nCount1 << endl;
//     cout << "Oqim 2 jami count = " << nCount2 << endl;
//
//     return 0;
// }


// 1.5-topshiriq

// #include <windows.h>
// #include <iostream>
// using namespace std;
//
// volatile UINT nCount1 = 0;
// volatile UINT nCount2 = 0;
//
// DWORD WINAPI thread1(LPVOID) {
//     for(;;) {
//         nCount1++;
//         Sleep(100);
//     }
//     return 0;
// }
//
// DWORD WINAPI thread2(LPVOID) {
//     for(;;) {
//         nCount2++;
//         Sleep(100);
//     }
//     return 0;
// }
//
// int main() {
//     HANDLE hThread1, hThread2;
//     DWORD IDThread1, IDThread2;
//     DWORD dwCount1, dwCount2;
//     char c;
//     bool thread1Active = true;
//     bool thread2Active = true;
//
//     cout << "=== Ikki oqimni galma-gal to'xtatish va ishga tushirish ===" << endl;
//
//     // Ikkala oqimni yaratish
//     hThread1 = CreateThread(NULL, 0, thread1, NULL, 0, &IDThread1);
//     hThread2 = CreateThread(NULL, 0, thread2, NULL, 0, &IDThread2);
//
//     if (hThread1 == NULL || hThread2 == NULL) {
//         cout << "Xatolik! Oqimlar yaratilmadi." << endl;
//         return GetLastError();
//     }
//
//     cout << "Oqim 1 yaratildi! ID: " << IDThread1 << endl;
//     cout << "Oqim 2 yaratildi! ID: " << IDThread2 << endl;
//     cout << "Ikkala oqim ishlamoqda..." << endl;
//
//     for (;;) {
//         cout << "\n---------------------------------" << endl;
//         cout << "Oqim 1 holati: " << (thread1Active ? "ISHLAMOQDA" : "TO'XTATILGAN") << endl;
//         cout << "Oqim 2 holati: " << (thread2Active ? "ISHLAMOQDA" : "TO'XTATILGAN") << endl;
//         cout << "---------------------------------" << endl;
//
//         cout << "\nTanlang: " << endl;
//         cout << "\t'n' - chiqish" << endl;
//         cout << "\t'v' - sonlarni ko'rish" << endl;
//         cout << "\t's' - galma-gal almashtirish (switch)" << endl;
//         cout << "\t'1' - faqat 1-oqimni yoqish" << endl;
//         cout << "\t'2' - faqat 2-oqimni yoqish" << endl;
//         cout << "\t'b' - ikkala oqimni yoqish" << endl;
//         cin >> c;
//
//         if (c == 'n') break;
//
//         switch (c) {
//         case 'v':
//             cout << "Oqim 1 count = " << nCount1 << endl;
//             cout << "Oqim 2 count = " << nCount2 << endl;
//             break;
//
//         case 's':
//             // Galma-gal almashtirish
//             if (thread1Active && thread2Active) {
//                 // Ikkisi ham ishlab tursa, 1ni to'xtatamiz
//                 dwCount1 = SuspendThread(hThread1);
//                 thread1Active = false;
//                 cout << "Oqim 1 to'xtatildi. Oqim 2 ishlayapti." << endl;
//             } else if (!thread1Active && thread2Active) {
//                 // 1 to'xtagan, 2 ishlayotgan bo'lsa
//                 dwCount2 = SuspendThread(hThread2);
//                 dwCount1 = ResumeThread(hThread1);
//                 thread1Active = true;
//                 thread2Active = false;
//                 cout << "Oqim 2 to'xtatildi. Oqim 1 ishga tushirildi." << endl;
//             } else if (thread1Active && !thread2Active) {
//                 // 1 ishlayotgan, 2 to'xtagan bo'lsa
//                 dwCount1 = SuspendThread(hThread1);
//                 dwCount2 = ResumeThread(hThread2);
//                 thread1Active = false;
//                 thread2Active = true;
//                 cout << "Oqim 1 to'xtatildi. Oqim 2 ishga tushirildi." << endl;
//             } else {
//                 // Ikkisi ham to'xtagan bo'lsa, 1ni ishga tushiramiz
//                 dwCount1 = ResumeThread(hThread1);
//                 thread1Active = true;
//                 cout << "Oqim 1 ishga tushirildi." << endl;
//             }
//             break;
//
//         case '1':
//             if (!thread1Active) {
//                 ResumeThread(hThread1);
//                 thread1Active = true;
//             }
//             if (thread2Active) {
//                 SuspendThread(hThread2);
//                 thread2Active = false;
//             }
//             cout << "Faqat Oqim 1 ishlamoqda!" << endl;
//             break;
//
//         case '2':
//             if (thread1Active) {
//                 SuspendThread(hThread1);
//                 thread1Active = false;
//             }
//             if (!thread2Active) {
//                 ResumeThread(hThread2);
//                 thread2Active = true;
//             }
//
//                 cout << "Faqat Oqim 2 ishlamoqda!" << endl;
//                 break;
//
//             case 'b':
//                 if (!thread1Active) {
//                     ResumeThread(hThread1);
//                     thread1Active = true;
//                 }
//                 if (!thread2Active) {
//                     ResumeThread(hThread2);
//                     thread2Active = true;
//                 }
//                 cout << "Ikkala oqim ishga tushirildi!" << endl;
//                 break;
//
//             default:
//                 cout << "Noto'g'ri buyruq!" << endl;
//                 break;
//         }
//     }
//
//     TerminateThread(hThread1, 0);
//     TerminateThread(hThread2, 0);
//     CloseHandle(hThread1);
//     CloseHandle(hThread2);
//
//     cout << "\nDastur tugadi." << endl;
//     cout << "Oqim 1 jami count = " << nCount1 << endl;
//     cout << "Oqim 2 jami count = " << nCount2 << endl;
//
//     return 0;
// }

// 2.1-topshiriq

// #include <windows.h>
//
// void ShowErrorMessageBox()
// {
//     DWORD dwError = GetLastError();
//     LPVOID lpMsgBuf;
//
//     FormatMessage(
//         FORMAT_MESSAGE_ALLOCATE_BUFFER |
//         FORMAT_MESSAGE_FROM_SYSTEM |
//         FORMAT_MESSAGE_IGNORE_INSERTS,
//         NULL,
//         dwError,
//         MAKELANGID(LANG_NEUTRAL, SUBLANG_DEFAULT),
//         (LPTSTR)&lpMsgBuf,
//         0,
//         NULL
//     );
//
//     TCHAR title[100];
//     wsprintf(title, TEXT("Win32 Xato (Kod: %d)"), dwError);
//
//     MessageBox(NULL, (LPCTSTR)lpMsgBuf, title, MB_OK | MB_ICONERROR);
//
//     LocalFree(lpMsgBuf);
// }
//
// int main()
// {
//     HANDLE h = NULL;
//
//     if (!CloseHandle(h))
//     {
//         ShowErrorMessageBox();
//     }
//
//     return 0;
// }


// 2.2-topshiriq

// #include <windows.h>
// #include <iostream>
// using namespace std;
//
// void ShowErrorConsole()
// {
//     DWORD dwError = GetLastError();
//     LPVOID lpMsgBuf;
//     char errmsg[512];
//
//     FormatMessage(
//         FORMAT_MESSAGE_ALLOCATE_BUFFER |
//         FORMAT_MESSAGE_FROM_SYSTEM |
//         FORMAT_MESSAGE_IGNORE_INSERTS,
//         NULL,
//         dwError,
//         MAKELANGID(LANG_NEUTRAL, SUBLANG_DEFAULT),
//         (LPTSTR)&lpMsgBuf,
//         0,
//         NULL
//     );
//
// #ifdef UNICODE
//     WideCharToMultiByte(CP_ACP, 0, (LPCWSTR)lpMsgBuf, -1, errmsg, 512, NULL, NULL);
//     CharToOemA(errmsg, errmsg);
// #else
//     CharToOemA((LPCSTR)lpMsgBuf, errmsg);
// #endif
//
//     cout << "=====================================" << endl;
//     cout << "  Win32 API xato!" << endl;
//     cout << "  Xatolik kodi: " << dwError << endl;
//     cout << "  Xabar: " << errmsg << endl;
//     cout << "=====================================" << endl;
//
//     LocalFree(lpMsgBuf);
// }
//
// int main()
// {
//     HANDLE h = NULL;
//
//     if (!CloseHandle(h))
//     {
//         ShowErrorConsole();
//     }
//
//     return 0;
// }


// 3.1-topshiriq

// #include <windows.h>
// #include <iostream>
//
// int main() {
//     wchar_t commandLine[MAX_PATH];
//     std::wcout << L"Jarayon nomini kiriting (masalan: Notepad.exe): ";
//     std::wcin.getline(commandLine, MAX_PATH);
//
//     STARTUPINFOW si{};
//     si.cb = sizeof(si);
//     PROCESS_INFORMATION pi{};
//
//     if (!CreateProcessW(
//         NULL,
//         commandLine,
//         NULL,
//         NULL,
//         FALSE,
//         0,
//         NULL,
//         NULL,
//         &si,
//         &pi
//     )) {
//         DWORD err = GetLastError();
//         std::wcerr << L"Yangi jarayon yaratilmadi. Xato kodi: " << err << L"\n";
//         return 0;
//     }
//
//     std::wcout << L"Jarayon yaratildi!\n";
//     WaitForSingleObject(pi.hProcess, INFINITE);
//
//     CloseHandle(pi.hThread);
//     CloseHandle(pi.hProcess);
// }


// 3.2-topshiriq x

// #include <windows.h>
// #include <iostream>
//
// using namespace std;
//
// int main()
// {
//     // Unicode buyruq satri
//     wchar_t lpszCommandLine[] =
//     L"C:\\Users\\Muhiddin\\Desktop\\Shaxsiy\\Universitet\\5-semestr\\Operatsion tizimlar\\1-topshiriq\\ConsoleProcess.exe p1 p2 p3";
//
//
//     // UNICODE STARTUPINFO
//     STARTUPINFOW si;
//     PROCESS_INFORMATION piCom;
//
//     ZeroMemory(&si, sizeof(STARTUPINFOW));
//     si.cb = sizeof(STARTUPINFOW);
//
//     // Unicode versiyaning CreateProcessW chaqirish
//     if (!CreateProcessW(
//         NULL,
//         lpszCommandLine,
//         NULL,
//         NULL,
//         FALSE,
//         CREATE_NEW_CONSOLE,
//         NULL,
//         NULL,
//         &si,
//         &piCom))
//     {
//         cout << "Yangi jarayon yaratilmadi." << endl;
//         cout << "Jarayon nomini yoki buyruq satrini tekshiring." << endl;
//         system("pause");
//         return 0;
//     }
//
//     cout << "Yangi jarayon yaratildi!" << endl;
//
//     CloseHandle(piCom.hThread);
//     CloseHandle(piCom.hProcess);
//
//     system("pause");
//     return 0;
// }




// 4.1 - topshiriq

// #include <windows.h>
// #include <iostream>
// #include <string>
//
// using namespace std;
//
// volatile int cnt;
//
// // Oqim funksiyasi
// DWORD WINAPI thread_func(LPVOID lpParam)
// {
//     for (;;)
//     {
//         cnt++;
//         Sleep(500);
//         wcout << L"cnt = " << cnt << endl;
//     }
//     return 0;
// }
//
// int main()
// {
//     char c;
//     wchar_t lpszComLine[80];
//     STARTUPINFOW si;
//     PROCESS_INFORMATION pi;
//     HANDLE hThread;
//     DWORD IDThread;
//
//     wcout << L"Oqimni ishga tushirish uchun istalgan tugmani bosing: ";
//     cin >> c;
//
//     // Oqim yaratamiz
//     hThread = CreateThread(
//         NULL,
//         0,
//         thread_func,
//         NULL,
//         0,
//         &IDThread
//     );
//
//     if (hThread == NULL)
//     {
//         wcout << L"Oqim yaratilmadi, xato kodi: " << GetLastError() << endl;
//         return 1;
//     }
//
//     // Oqim vorisligini o'rnatamiz
//     if (!SetHandleInformation(hThread, HANDLE_FLAG_INHERIT, HANDLE_FLAG_INHERIT))
//     {
//         wcout << L"Vorislik o'zgarmadi." << endl;
//         system("pause");
//         return GetLastError();
//     }
//
//     // Bola-jarayonni ishga tushiramiz
//     ZeroMemory(&si, sizeof(STARTUPINFOW));
//     si.cb = sizeof(STARTUPINFOW);
//
//     // Buyruq qatorini tashkil qilamiz
//     wstring tmp = L"D:\\OTConsolApp\\BolaProcess.exe " + to_wstring((intptr_t)hThread);
//
//     // wcsncpy_s to'g'ri chaqirilishi
//     wcsncpy_s(lpszComLine, tmp.c_str(), _TRUNCATE);
//
//     // Unicode CreateProcess ishlatish
//     if (!CreateProcessW(
//             NULL,
//             lpszComLine,
//             NULL,
//             NULL,
//             TRUE,
//             CREATE_NEW_CONSOLE,
//             NULL,
//             NULL,
//             &si,
//             &pi))
//     {
//         wcout << L"Yangi process yaratilmadi. Xato kodi: " << GetLastError() << endl;
//         return 1;
//     }
//
//     // Oqim yopilishini kutamiz
//     WaitForSingleObject(hThread, INFINITE);
//
//     system("pause");
//
//     // Handle'larni yopamiz
//     CloseHandle(pi.hProcess);
//     CloseHandle(pi.hThread);
//     CloseHandle(hThread);
//
//     return 0;
// }