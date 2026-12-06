import 'dart:io';

void main() {
  stdout.write('Ro`yxat elementlarini probel bilan kiriting: ');
  List<double> sonlar = (stdin.readLineSync() ?? '')
      .trim()
      .split(RegExp(r'\s+'))
      .map((e) => double.tryParse(e))
      .whereType<double>()
      .toList();

  stdout.write("A sonini kiriting: ");
  double a = double.parse(stdin.readLineSync() ?? '0');
  stdout.write("B sonini kiriting: ");
  int b = int.parse(stdin.readLineSync() ?? '0');

  sonlar[b] += a;

  print("Natija: $sonlar");
}
