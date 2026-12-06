import 'dart:io';
import 'dart:math';

void main() {
  stdout.write('n: ');
  int n = int.parse(stdin.readLineSync() ?? '');

  double natija = sqrt(n * n * n - n) / n;

  print('Natija: ${natija}');
}
