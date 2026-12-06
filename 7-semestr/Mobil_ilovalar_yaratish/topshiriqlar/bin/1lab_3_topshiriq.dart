import 'dart:io';

void main() {
  stdout.write('satr: ');
  String str = stdin.readLineSync() ?? '';

  stdout.write('harf: ');
  String letter = stdin.readLineSync() ?? '';

  int count = 0;
  int first = -1;
  for (int i = 0; i < str.length; i++) {
    if (str.substring(i, i + 1) == letter) count++;
    if ((str.substring(i, i + 1) == letter) & (first == -1)) first = i;
  }
  print('${count} marta uchraydi');
  print('${first}-indexda birinchi marta uchraydi');
}
