import 'dart:io';

void main() {
  stdout.write('To`plam elementlarini kiriting (probel bilan): ');
  Set<int> toplam = (stdin.readLineSync() ?? '')
      .trim()
      .split(RegExp(r'\s+'))
      .map((e) => int.tryParse(e))
      .whereType<int>()
      .toSet();

  stdout.write('A sonini kiriting: ');
  int a = int.parse(stdin.readLineSync() ?? '0');

  bool mavjud = toplam.contains(a);

  (mavjud)
      ? print('$a soni to`plamda MAVJUD.')
      : print('$a soni to`plamda MAVJUD EMAS.');
}
