import 'dart:io';

void main() {
  stdout.write('val1: ');
  int val1 = int.parse(stdin.readLineSync() ?? '');
  stdout.write('val2: ');
  int val2 = int.parse(stdin.readLineSync() ?? '');

  /// 1-versiya (if else)
  if (val1 % val2 == 0) {
    print("Bingo!");
  } else {
    print(val1 % val2);
  }

  /// 2-versiya (switch case)
  switch (val1 % val2) {
    case 0:
      print("bingo!");
      break;
    default:
      print(val1 % val2);
  }
}
