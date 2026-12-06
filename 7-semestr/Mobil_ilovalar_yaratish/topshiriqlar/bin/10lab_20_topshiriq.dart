import "dart:io";

int ekub(int a, int b) {
  while (true) {
    if (a == b) {
      break;
    } else if (a > b) {
      a = a - b;
    } else if (a < b) {
      b = b - a;
    }
  }
  return a;
}

void main() {
  stdout.write("A => ");
  int a = int.parse(stdin.readLineSync() ?? '');
  stdout.write("B => ");
  int b = int.parse(stdin.readLineSync() ?? '');

  print(ekub(a, b));
}
