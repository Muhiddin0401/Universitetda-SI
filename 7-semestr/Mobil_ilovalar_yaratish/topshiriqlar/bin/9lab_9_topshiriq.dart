import 'dart:io';

void main() {
  Map<int, String> mapData = {};

  stdout.write('Nechta element kiritasiz? ');
  int n = int.parse(stdin.readLineSync() ?? '0');

  for (int i = 0; i < n; i++) {
    stdout.write('${i + 1}-element kaliti (int): ');
    int key = int.parse(stdin.readLineSync() ?? '0');

    stdout.write('${i + 1}-element qiymati (String): ');
    String value = stdin.readLineSync() ?? '';

    mapData[key] = value;
  }

  stdout.write('\nA satrini kiriting: ');
  String a = stdin.readLineSync() ?? '';

  mapData.removeWhere((key, value) => value.endsWith(a));

  print('\nNatijaviy Map: $mapData');
}
