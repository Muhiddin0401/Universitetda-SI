import 'dart:io';

int power(int n, int k) {
  if (k == 0) return 1;
  return n * power(n, k - 1);
}

void main() {
  stdout.write('\nn sonini kiriting: ');
  int n = int.parse(stdin.readLineSync() ?? '0');
  stdout.write('\nk sonini kiriting: ');
  int k = int.parse(stdin.readLineSync() ?? '0');

  print("$n^$k = ${power(n, k)}");
}
