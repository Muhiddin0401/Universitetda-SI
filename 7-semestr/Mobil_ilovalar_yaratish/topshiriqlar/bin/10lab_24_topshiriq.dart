import 'dart:io';

int engKopUchragan(List<int> royxat) {
  Map<int, int> hisob = {};
  for (var son in royxat) {
    hisob[son] = (hisob[son] ?? 0) + 1;
  }

  int maxTakrorlanish = 0;
  for (var soni in hisob.values) {
    if (soni > maxTakrorlanish) {
      maxTakrorlanish = soni;
    }
  }

  List<int> engKoplar = [];
  for (var entry in hisob.entries) {
    if (entry.value == maxTakrorlanish) {
      engKoplar.add(entry.key);
    }
  }

  engKoplar.sort();
  return engKoplar.first;
}

void main() {
  stdout.write("Butun sonlarni probel bilan kiriting: ");
  String? kiritish = stdin.readLineSync();

  if (kiritish == null || kiritish.trim().isEmpty) {
    print("Hech qanday son kiritilmadi.");
    return;
  }

  List<int> sonlar = kiritish
      .trim()
      .split(RegExp(r'\s+'))
      .map((e) => int.parse(e))
      .toList();

  int natija = engKopUchragan(sonlar);
  print("Natija: $natija");
}
