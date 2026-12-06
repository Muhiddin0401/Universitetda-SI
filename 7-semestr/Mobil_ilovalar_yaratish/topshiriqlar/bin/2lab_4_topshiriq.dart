import 'dart:io';

void main() {
  stdout.write('1-qiymat: ');
  int val1 = int.parse(stdin.readLineSync() ?? '');

  stdout.write('2-qiymat: ');
  int val2 = int.parse(stdin.readLineSync() ?? '');

  int natija = (val1 * 3 + val1) ~/ 4 - val2;

  print('Natija: ${natija}');
}
