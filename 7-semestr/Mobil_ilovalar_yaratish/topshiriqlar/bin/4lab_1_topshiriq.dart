import 'dart:io';

void main() {
  stdout.write('Oyni raqamlarda kiriting: ');
  int z = int.parse(stdin.readLineSync() ?? '');

  if (z == 1 || z == 2 || z == 12) {
    print("Qish fasli");
  } else if (z == 3 || z == 4 || z == 5) {
    print("Bahor fasli");
  } else if (z == 6 || z == 7 || z == 8) {
    print("Yoz fasli");
  } else if (z == 9 || z == 10 || z == 11) {
    print("Kuz fasli");
  } else {
    print("Kiritishda xatolik!!!");
  }

  switch (z) {
    case 12 || 1 || 2:
      print("Fasl - Qish");
      break;
    case 3 || 4 || 5:
      print("Fasl - Bahor");
      break;
    case 6 || 7 || 8:
      print("Fasl - Yoz");
      break;
    case 9 || 10 || 11:
      print("Fasl - Kuz");
      break;
    default:
      print("Kiritishda xatolik!");
  }
}
