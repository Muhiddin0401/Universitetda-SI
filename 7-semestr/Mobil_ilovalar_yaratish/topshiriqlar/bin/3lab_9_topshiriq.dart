void main() {
  Map<String, dynamic> student = {
    "nickname": "Alex",
    "age": 35,
    "course": 2,
    "teacher": {
      "name": "Max",
      "age": 40,
      "courses": [1, 2, 3],
    },
  };

  Map<String, dynamic> teacher = student['teacher'];
  String nickname = teacher['name'];
  int age = teacher['age'];
  List courses = teacher['courses'];

  print("Nickname: $nickname");
  print("Yoshi: $age");
  print("Courses: $courses");
}
