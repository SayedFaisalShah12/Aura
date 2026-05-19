import 'package:equatable/equatable.dart';

class Weather extends Equatable {
  final String locationName;
  final double temperatureC;
  final String conditionText;
  final double windKph;
  final int humidity;
  final double feelsLikeC;
  final bool isDay;

  const Weather({
    required this.locationName,
    required this.temperatureC,
    required this.conditionText,
    required this.windKph,
    required this.humidity,
    required this.feelsLikeC,
    required this.isDay,
  });

  @override
  List<Object?> get props => [
        locationName,
        temperatureC,
        conditionText,
        windKph,
        humidity,
        feelsLikeC,
        isDay,
      ];
}
