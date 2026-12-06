import 'dart:io';

void main() {
  stdout.write('1-qiymat: ');
  int val1 = int.parse(stdin.readLineSync() ?? '');

  stdout.write('2-qiymat: ');
  int val2 = int.parse(stdin.readLineSync() ?? '');

  stdout.write('3-qiymat: ');
  int val3 = int.parse(stdin.readLineSync() ?? '');

  int natija = (val1 + val2) ~/ (val2 - val3);

  print('Natija: ${natija}');
}
