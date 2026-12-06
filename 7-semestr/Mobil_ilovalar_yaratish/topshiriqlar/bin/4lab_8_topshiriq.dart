import 'dart:io';

void main() {
  stdout.write('Butun son kiriting: ');
  int son = int.parse(stdin.readLineSync() ?? '');

  /// 1-versiya (if else)
  if (son >= -15 && son <= 10) {
    print("Yes");
  } else {
    print("No");
  }

  /// 2-versiya (switch case)
  switch (son >= -15 && son <= 10) {
    case true:
      print("Yes");
      break;
    default:
      print("No");
  }
}
