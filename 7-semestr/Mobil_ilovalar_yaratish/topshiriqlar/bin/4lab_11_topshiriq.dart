import 'dart:io';

void main() {
  stdout.write('X: ');
  double x = double.parse(stdin.readLineSync() ?? '');
  stdout.write('Y: ');
  double y = double.parse(stdin.readLineSync() ?? '');

  /// 1-versiya (if else)
  if (x * x + y * y == 25) {
    print("Yes");
  } else {
    print("No");
  }

  /// 2-versiya (switch case)
  switch (x * x + y * y == 25) {
    case true:
      print("Yes");
      break;
    default:
      print("No");
  }
}
