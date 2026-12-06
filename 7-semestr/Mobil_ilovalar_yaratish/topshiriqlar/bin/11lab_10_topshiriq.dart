import 'dart:io';

// 10-topshiriq: ikki sonning eng katta umumiy bo'luvchisini (EKUB) qaytaruvchi
// rekursiv funksiya (Yevklid algoritmi)

/// Butun son kiritishni so'raydi. Noto'g'ri kiritilsa, qayta so'raydi.
int readInt(String prompt) {
  while (true) {
    stdout.write(prompt);
    final value = int.tryParse(stdin.readLineSync()?.trim() ?? '');
    if (value != null) return value;
    print("Xato: butun son kiriting. Qayta urinib ko'ring.");
  }
}

int gcd(int a, int b) {
  if (b == 0) return a.abs();
  return gcd(b, a % b);
}

void runTests() {
  var passed = 0;
  var failed = 0;

  void check(String name, int actual, int expected) {
    if (actual == expected) {
      passed++;
    } else {
      failed++;
      print("XATO: $name -> kutilgan: $expected, olingan: $actual");
    }
  }

  check("gcd(12, 18)", gcd(12, 18), 6);
  check("gcd(7, 0)", gcd(7, 0), 7);
  check("gcd(17, 5)", gcd(17, 5), 1);
  check("gcd(-24, 36)", gcd(-24, 36), 12);

  print("Testlar natijasi: $passed ta o'tdi, $failed ta xato.");
}

void main() {
  runTests();

  final a = readInt("Birinchi sonni kiriting: ");
  final b = readInt("Ikkinchi sonni kiriting: ");
  print("EKUB($a, $b) = ${gcd(a, b)}");
}
