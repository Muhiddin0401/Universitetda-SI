import 'dart:io';

void main() {
  stdout.write('satr: ');
  String str = stdin.readLineSync() ?? '';

  stdout.write('belgi1: ');
  String letter1 = stdin.readLineSync() ?? '';
  stdout.write('belgi2: ');
  String letter2 = stdin.readLineSync() ?? '';

  str = str.replaceAll(letter1, letter2);

  print(str);
}
