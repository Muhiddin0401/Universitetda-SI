void main() {
  Map<String, dynamic> mapp = {
    "id": 25,
    "box": {
      "width": 15,
      "height": 25,
      "coords": {"x": -7, "y": 11},
    },
  };

  var coordsMap = mapp['box']['coords'] as Map<String, dynamic>;
  int coords = coordsMap.values.cast<int>().reduce((a, b) => a + b);

  print("coords: $coords");
}
