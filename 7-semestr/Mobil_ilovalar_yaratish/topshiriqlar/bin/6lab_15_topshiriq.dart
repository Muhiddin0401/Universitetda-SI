import 'dart:io';

void main() {
  stdout.write("Son kiriting: ");
  int son = int.parse(stdin.readLineSync() ?? '0');

  int bitlari = son.toRadixString(2).length;

  print("$son soni $bitlari bit joy oladi.");
}
