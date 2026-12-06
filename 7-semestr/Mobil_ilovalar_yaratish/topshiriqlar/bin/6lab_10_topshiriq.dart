import 'dart:io';

void main() {
  stdout.write("Son kiriting: ");
  int son = int.parse(stdin.readLineSync() ?? '0');

  int son2 = son >> 2;
  String ikkilikda = son2.toRadixString(2);

  print("Natija: $son2. Ikkilikda: $ikkilikda");
}
