import "dart:io";

List create(int a, int b, int c) {
  List list = [];
  for (int i = a; i <= b; i += c) {
    list.add(i);
  }
  return list;
}

void main() {
  stdout.write("A => ");
  int a = int.parse(stdin.readLineSync() ?? '');
  stdout.write("B => ");
  int b = int.parse(stdin.readLineSync() ?? '');
  stdout.write("C => ");
  int c = int.parse(stdin.readLineSync() ?? '');

  print(create(a, b, c));
}
