import 'dart:io';

void main() {
  stdout.write('To`plam elementlarini probel bilan kiriting: ');
  List<int> sonlar = (stdin.readLineSync() ?? '')
      .trim()
      .split(RegExp(r'\s+'))
      .map((e) => int.tryParse(e))
      .whereType<int>()
      .toList();

  Set<int> sonlar2 = sonlar.toSet();

  int summa = sonlar2.reduce((a, b) => a + b);
  print("To`plam: $sonlar2. Yig`indi: $summa");
}
