import 'dart:io';

void main() {
  Map<int, int> mapData = {};

  stdout.write('Nechta element kiritasiz? ');
  int n = int.parse(stdin.readLineSync() ?? '0');

  for (int i = 0; i < n; i++) {
    stdout.write('${i + 1}-element kaliti (int): ');
    int key = int.parse(stdin.readLineSync() ?? '0');

    stdout.write('${i + 1}-element qiymati (int): ');
    int value = int.parse(stdin.readLineSync() ?? '0');

    mapData[key] = value;
  }

  stdout.write('\nA sonini kiriting: ');
  int a = int.parse(stdin.readLineSync() ?? '1');

  mapData.removeWhere((key, value) => (key % a == 0) && (value % a == 0));

  int kupaytma = 1;
  for (var entry in mapData.entries) {
    kupaytma *= entry.key * entry.value;
  }

  print('\nNatijaviy Map: $mapData');
  print(
    'Qolgan kalit va qiymatlarning ko\'paytmasi: ${mapData.isEmpty ? 0 : kupaytma}',
  );
}
