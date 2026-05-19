import 'package:flutter_bloc/flutter_bloc.dart';
import 'weather_event.dart';
import 'weather_state.dart';
import '../../domain/usecases/get_current_weather.dart';

class WeatherBloc extends Bloc<WeatherEvent, WeatherState> {
  final GetCurrentWeather getCurrentWeather;

  WeatherBloc({required this.getCurrentWeather}) : super(WeatherInitial()) {
    on<FetchCurrentWeather>((event, emit) async {
      emit(WeatherLoading());
      
      final failureOrWeather = await getCurrentWeather(event.lat, event.lon);
      
      failureOrWeather.fold(
        (failure) => emit(WeatherError(message: failure.message)),
        (weather) => emit(WeatherLoaded(weather: weather)),
      );
    });
  }
}
