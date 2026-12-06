import 'dart:io';

void main() {
  stdout.write('Sonlarni bo`shliq bilan ajratib kiriting: ');
  String input = stdin.readLineSync() ?? '';

  List<double> sonlar = input
      .trim()
      .split(RegExp(r'\s+'))
      .where((element) => element.isNotEmpty)
      .map((element) => double.parse(element))
      .toList();

  double sum = 0;

  for (int i = 0; i < sonlar.length; i += 2) {
    sum = sum + sonlar[i];
  }

  print('Juft indeksdagi sonlar yigindisi: $sum');
}
