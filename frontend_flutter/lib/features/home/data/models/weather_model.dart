import '../../domain/entities/weather.dart';

class WeatherModel extends Weather {
  const WeatherModel({
    required super.locationName,
    required super.temperatureC,
    required super.conditionText,
    required super.windKph,
    required super.humidity,
    required super.feelsLikeC,
    required super.isDay,
  });

  factory WeatherModel.fromJson(Map<String, dynamic> json) {
    final current = json['current'];
    return WeatherModel(
      locationName: json['location_name'],
      temperatureC: current['temperature_c'].toDouble(),
      conditionText: current['condition_text'],
      windKph: current['wind_kph'].toDouble(),
      humidity: current['humidity'],
      feelsLikeC: current['feels_like_c'].toDouble(),
      isDay: current['is_day'],
    );
  }
}
