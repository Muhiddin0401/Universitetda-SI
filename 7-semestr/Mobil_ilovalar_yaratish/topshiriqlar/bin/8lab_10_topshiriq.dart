import 'dart:io';

void main() {
  stdout.write('A to`plam elementlarini kiriting (probel bilan): ');
  Set<int> setA = (stdin.readLineSync() ?? '')
      .trim()
      .split(RegExp(r'\s+'))
      .map((e) => int.tryParse(e))
      .whereType<int>()
      .toSet();

  stdout.write('B to`plam elementlarini kiriting (probel bilan): ');
  Set<int> setB = (stdin.readLineSync() ?? '')
      .trim()
      .split(RegExp(r'\s+'))
      .map((e) => int.tryParse(e))
      .whereType<int>()
      .toSet();

  Set<int> kesishma = setA.intersection(setB);

  int yigindi = kesishma.fold(0, (sum, elem) => sum + elem);

  print('\nA va B kesishmasi: $kesishma');
  print('Kesishma elementlari yig`indisi: $yigindi');
}
