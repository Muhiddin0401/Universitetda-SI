void main() {
  Map<String, int> foydalanuvchiMap = {
    'key': 1,
    'Navbahor': 2,
    'Neftchi': 3,
    'Andijon': 4,
    'Quqon_1912': 5,
  };

  int kupaytma = 1;
  bool kalitMavjud = false;

  for (var user in foydalanuvchiMap.entries) {
    if (user.key == "Key") {
      kalitMavjud = true;
    }
    kupaytma *= user.value;
  }

  if (kupaytma > 38 && kalitMavjud) {
    print(foydalanuvchiMap);
  } else {
    print('Pattern no matched');
  }
}
