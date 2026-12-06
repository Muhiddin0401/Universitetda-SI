import 'dart:io';

void main() {
  stdout.write("Toq son kiriting: ");
  int son = int.parse(stdin.readLineSync() ?? '0');

  int son2 = son & ~1;
  String ikkilik = son2.toRadixString(2);
  int n = ~1;
  String ikkilik2 = n.toRadixString(2);
  print(ikkilik2);
  print("Natija: $son2. Ikkilikda: $ikkilik");
}
