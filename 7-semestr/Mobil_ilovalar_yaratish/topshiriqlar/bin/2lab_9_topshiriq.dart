import 'dart:io';

void main() {
  stdout.write('Sonlarni boʻshliq bilan ajratib kiriting: ');
  String input = stdin.readLineSync() ?? '';

  List<int> sonlar = input
      .trim()
      .split(RegExp(r'\s+'))
      .where((element) => element.isNotEmpty)
      .map((element) => int.parse(element))
      .toList();

  int natija = sonlar[2] * sonlar[4];

  print('2- va 4-sonlar kupaytmasi: $natija');
}
