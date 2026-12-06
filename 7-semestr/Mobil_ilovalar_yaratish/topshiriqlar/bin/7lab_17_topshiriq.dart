import 'dart:io';

void main() {
  stdout.write('Ro`yxat elementlarini probel bilan kiriting: ');
  List<String> list = (stdin.readLineSync() ?? '')
      .trim()
      .split(RegExp(r'\s+'))
      .toList();

  stdout.write("A sonini kiriting: ");
  int a = int.parse(stdin.readLineSync() ?? '0');
  stdout.write("B sonini kiriting: ");
  int b = int.parse(stdin.readLineSync() ?? '0');

  list.removeRange(a, b);

  print("Natija: $list");
}
