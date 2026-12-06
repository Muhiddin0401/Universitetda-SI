import 'dart:io';

void main() {
  stdout.write("Satrni kiriting: ");
  String satr = stdin.readLineSync() ?? '0';

  List<String> belgilar = satr.split('');
  Set<String> belgilarSet = belgilar.toSet();
  List<String> noyob = belgilarSet.toList();

  print("Noyob belgilardan iborat list: \n $noyob");
}
