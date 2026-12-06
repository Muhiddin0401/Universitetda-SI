import 'dart:io';

void main() {
  stdout.write('n: ');
  int n = int.parse(stdin.readLineSync() ?? '');

  int natija = (2 * n * n - 4 * n + 10) ~/ (2 * n);

  print('Natija: ${natija}');
}
