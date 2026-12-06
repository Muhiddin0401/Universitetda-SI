import 'dart:io';

extension CharAt on String {
  String charAt(int i) => substring(i, i + 1);
}

String uchBelgi(String s) {
  String str = s.charAt(0) + s.charAt(s.length ~/ 2) + s.charAt(s.length - 1);
  return str;
}

void main() {
  stdout.write('str1: ');
  String str1 = stdin.readLineSync() ?? '';

  stdout.write('str2: ');
  String str2 = stdin.readLineSync() ?? '';

  String str3 = uchBelgi(str1) + uchBelgi(str2);

  print(str3);
}
