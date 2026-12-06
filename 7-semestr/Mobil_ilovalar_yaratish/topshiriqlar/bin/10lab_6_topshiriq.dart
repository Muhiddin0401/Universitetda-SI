int? search(Map<int, String> map, String qiymat) {
  for (var entry in map.entries) {
    if (qiymat == entry.value) {
      return entry.key;
    }
  }
  return null;
}

void main() {
  Map<int, String> yoshlar = {20: "Ali", 30: "Vali", 40: "Gani"};

  String qiymat = "Gani";

  print(search(yoshlar, qiymat));
}
