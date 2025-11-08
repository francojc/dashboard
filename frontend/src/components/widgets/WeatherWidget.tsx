/**
 * Weather Widget - Current Weather & Forecast
 */
import { motion } from 'framer-motion';
import { Cloud, Droplets, Wind, Eye, Gauge } from 'lucide-react';
import type { WeatherData } from '../../lib/api';

interface WeatherWidgetProps {
  weather: WeatherData;
}

const WeatherWidget = ({ weather }: WeatherWidgetProps) => {
  const { current, forecast } = weather;

  const getWeatherIcon = (iconCode: string) => {
    return `https://openweathermap.org/img/wn/${iconCode}@2x.png`;
  };

  return (
    <motion.div
      className="widget"
      whileHover={{ scale: 1.02 }}
      transition={{ type: 'spring', stiffness: 300 }}
    >
      <div className="widget-header">
        <Cloud className="w-6 h-6" />
        <h2>Weather</h2>
      </div>

      {/* Current Weather */}
      <div className="flex items-center justify-between mb-6">
        <div className="flex items-center gap-4">
          <img
            src={getWeatherIcon(current.icon)}
            alt={current.description}
            className="w-24 h-24 weather-icon"
          />
          <div>
            <div className="text-5xl font-bold text-white">
              {current.temp}{current.temp_unit}
            </div>
            <div className="text-lg text-gray-400 capitalize">
              {current.description}
            </div>
            <div className="text-sm text-gray-500">
              Feels like {current.feels_like}{current.temp_unit}
            </div>
          </div>
        </div>
      </div>

      {/* Weather Details Grid */}
      <div className="grid grid-cols-2 gap-3 mb-6">
        <div className="flex items-center gap-2 text-sm">
          <Droplets className="w-4 h-4 text-blue-400" />
          <span className="text-gray-400">Humidity:</span>
          <span className="font-semibold">{current.humidity}%</span>
        </div>
        <div className="flex items-center gap-2 text-sm">
          <Wind className="w-4 h-4 text-cyan-400" />
          <span className="text-gray-400">Wind:</span>
          <span className="font-semibold">{current.wind_speed} {current.wind_unit}</span>
        </div>
        <div className="flex items-center gap-2 text-sm">
          <Eye className="w-4 h-4 text-purple-400" />
          <span className="text-gray-400">Visibility:</span>
          <span className="font-semibold">{current.visibility} km</span>
        </div>
        <div className="flex items-center gap-2 text-sm">
          <Gauge className="w-4 h-4 text-pink-400" />
          <span className="text-gray-400">Pressure:</span>
          <span className="font-semibold">{current.pressure} hPa</span>
        </div>
      </div>

      {/* 5-Day Forecast */}
      <div>
        <h3 className="text-sm font-semibold text-gray-400 mb-3">5-Day Forecast</h3>
        <div className="grid grid-cols-5 gap-2">
          {forecast.slice(0, 5).map((day, index) => (
            <motion.div
              key={index}
              className="text-center p-2 rounded-lg bg-white/5 hover:bg-white/10 transition-colors"
              whileHover={{ y: -4 }}
            >
              <div className="text-xs text-gray-400 mb-1">{day.day}</div>
              <img
                src={getWeatherIcon(day.icon)}
                alt={day.description}
                className="w-10 h-10 mx-auto"
              />
              <div className="text-sm font-semibold mt-1">
                {day.temp_high}°
              </div>
              <div className="text-xs text-gray-500">
                {day.temp_low}°
              </div>
            </motion.div>
          ))}
        </div>
      </div>
    </motion.div>
  );
};

export default WeatherWidget;
