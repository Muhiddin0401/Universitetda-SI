import 'dart:io';

void main() {
  stdout.write("Sonni kiriting: ");
  int son = int.parse(stdin.readLineSync() ?? '0');

  int natija = son << 4;

  String ikkilik = natija.toRadixString(2);

  print('$natija ni ikkilik ko`rinishi: $ikkilik');
}
