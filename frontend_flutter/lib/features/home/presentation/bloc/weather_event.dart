import 'package:equatable/equatable.dart';

abstract class WeatherEvent extends Equatable {
  const WeatherEvent();

  @override
  List<Object> get props => [];
}

class FetchCurrentWeather extends WeatherEvent {
  final double lat;
  final double lon;

  const FetchCurrentWeather({required this.lat, required this.lon});

  @override
  List<Object> get props => [lat, lon];
}
