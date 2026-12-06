import 'dart:io';
import 'dart:math';

void main() {
  stdout.write('Z ni kiriting: ');
  int z = int.parse(stdin.readLineSync() ?? '');

  double sum = 0;

  for (int n = 1; n < z + 1; n++) {
    sum += sqrt(pow(3.5 * n, 3)) / 4;
  }

  print('Yigindi: $sum');
}
