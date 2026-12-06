void main() {
  Map<int, String> foydalanuvchiMap = {
    666: 'Superliga',
    10: 'Navbahor',
    900: 'Neftchi',
    1000: 'Andijon',
  };

  bool uzunlikMos = foydalanuvchiMap.length < 5;
  bool kalitMavjud =
      foydalanuvchiMap.containsKey(999) || foydalanuvchiMap.containsKey(666);

  if (uzunlikMos && kalitMavjud) {
    print(foydalanuvchiMap);
  } else {
    print('Pattern no matched');
  }
}
