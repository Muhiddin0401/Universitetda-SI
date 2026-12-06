import '../l10n/t.dart';

const List<String> _tipsUz = [
  'Lift o\'rniga zinadan foydalaning — kuniga 300–400 qadam qo\'shiladi.',
  'Telefon bilan gaplashganda yuring, o\'tirmang.',
  'Ertalab bir stakan suv ichish hushyorlikni oshiradi.',
  'Har soatda 2–3 daqiqa turib cho\'zilib oling.',
  'Qisqa masofaga mashina o\'rniga piyoda yoki velosipedda boring.',
  'Kuniga 7–9 soat uxlash tiklanish uchun muhim.',
  'Ovqatdan keyin 10 daqiqa yurish ovqat hazm bo\'lishiga yordam beradi.',
  'Haftasiga kamida 150 daqiqa o\'rtacha faollik tavsiya etiladi.',
  'Mashqdan oldin 5 daqiqa isinib oling, keyin cho\'zilishni unutmang.',
  'Do\'st bilan birga mashq qilish motivatsiyani oshiradi.',
  'Kichik maqsad qo\'ying: bugun kechagidan 500 qadam ko\'p yuring.',
  'Musiqa yoki podkast yurishni qiziqarli qiladi.',
  'Suvni chanqamasdan oldin iching.',
  'Bir kunlik tanaffus ham normal, asosiysi — qaytib kelish.',
  'Tez yurish yengil yugurishga yaqin foyda beradi.',
];

const List<String> _tipsRu = [
  'Поднимайтесь по лестнице вместо лифта — это 300–400 шагов в день.',
  'Разговаривайте по телефону на ходу, а не сидя.',
  'Стакан воды утром помогает взбодриться.',
  'Каждый час вставайте и разминайтесь 2–3 минуты.',
  'На короткие расстояния ходите пешком или ездите на велосипеде.',
  'Сон 7–9 часов в сутки важен для восстановления.',
  'Прогулка 10 минут после еды помогает пищеварению.',
  'Рекомендуется не менее 150 минут умеренной активности в неделю.',
  'Разминайтесь 5 минут перед тренировкой и не забывайте о растяжке.',
  'Тренировки с другом повышают мотивацию.',
  'Поставьте маленькую цель: пройдите сегодня на 500 шагов больше, чем вчера.',
  'Музыка или подкаст делают прогулку интереснее.',
  'Пейте воду, не дожидаясь жажды.',
  'Один день отдыха — это нормально, главное — вернуться.',
  'Быстрая ходьба по пользе близка к лёгкому бегу.',
];

String tipOfDay(DateTime d, T t) {
  final dayOfYear = d.difference(DateTime(d.year, 1, 1)).inDays;
  final list = t.isRu ? _tipsRu : _tipsUz;
  return list[dayOfYear % list.length];
}
