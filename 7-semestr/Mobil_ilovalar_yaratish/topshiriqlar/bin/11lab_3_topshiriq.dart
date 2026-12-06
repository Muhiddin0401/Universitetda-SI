import 'dart:io';

int maxRecursive(List<int> list, [int index = 0]) {
  if (index == list.length - 1) return list[index];
  final maxOfRest = maxRecursive(list, index + 1);
  return list[index] > maxOfRest ? list[index] : maxOfRest;
}

void main() {
  stdout.write('Ro`yxat elementlarini probel bilan kiriting: ');
  List<int> list = (stdin.readLineSync() ?? '')
      .trim()
      .split(RegExp(r'\s+'))
      .map((e) => int.tryParse(e))
      .whereType<int>()
      .toList();
  print("Eng katta qiymat: ${maxRecursive(list)}");
}
