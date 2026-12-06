import 'dart:io';

void main() {
  Map<int, double> mapData = {};

  stdout.write('Nechta element kiritasiz? ');
  int n = int.parse(stdin.readLineSync() ?? '0');

  for (int i = 0; i < n; i++) {
    stdout.write('${i + 1}-element kaliti (int): ');
    int key = int.parse(stdin.readLineSync() ?? '0');

    stdout.write('${i + 1}-element qiymati (double): ');
    double value = double.parse(stdin.readLineSync() ?? '0');

    mapData[key] = value;
  }

  stdout.write('\nA sonini kiriting: ');
  double a = double.parse(stdin.readLineSync() ?? '0');

  mapData.removeWhere((key, value) => key <= a);

  double yigindi = mapData.values.fold(0.0, (sum, val) => sum + val);

  print('\nNatijaviy Map: $mapData');
  print('Qolgan qiymatlar yig`indisi: $yigindi');
}
