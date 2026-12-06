// 3.2-proc
#include <iostream>
using namespace std;

int main(int argc, char* argv[]) {
    cout << "Men proc2.exe ichidagi bola jarayonman!\n";

    cout << "Argumentlar:\n";
    for (int i = 0; i < argc; i++) {
        cout << "argv[" << i << "] = " << argv[i] << endl;
    }

    system("pause");
    return 0;
}