import 'dart:io';

void main() {
  stdout.write('Ro`yxat elementlarini probel bilan kiriting: ');
  List<int> sonlar = (stdin.readLineSync() ?? '')
      .trim()
      .split(RegExp(r'\s+'))
      .map((e) => int.tryParse(e))
      .whereType<int>()
      .toList();

  stdout.write("A sonini kiriting: ");
  int a = int.parse(stdin.readLineSync() ?? '0');

  List<int> natija = sonlar.map((n) => n + a).toList();
  natija.add(a);
  print("Natija: $natija");
}
