import 'dart:io';

int kupaytirish(Set<int> toplam) {
  int sum = 1;
  for (int number in toplam) {
    sum *= number;
  }
  return sum;
}

void main() {
  stdout.write("To'plam elementlarini kiriting: ");
  Set<int> toplam = (stdin.readLineSync() ?? '')
      .trim()
      .split(RegExp(r'\s+'))
      .map((e) => int.tryParse(e))
      .whereType<int>()
      .toSet();

  print(kupaytirish(toplam));
}
