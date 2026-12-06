import 'dart:io';

void main() {
  stdout.write('val1: ');
  double x = double.parse(stdin.readLineSync() ?? '');
  stdout.write('val2: ');
  double y = double.parse(stdin.readLineSync() ?? '');

  /// 1-versiya (if else)
  if (x == y) {
    print("True");
  } else {
    print("False");
  }

  /// 2-versiya (switch case)
  switch (x == y) {
    case true:
      print("True");
      break;
    default:
      print("False");
  }

  /// 3-versiya (?:)
  (x == y) ? print("True") : print("False");
}
